"""Invoice library: inbox scan, SHA-256 de-duplication and filing.

One single pipeline for both ways in:
- a file dropped in <storage>/inbox (Samba, NAS, network scanner) is taken
  once its size and date did not change between two scans (file complete);
- a file sent with the panel upload is written to the inbox, then taken at once.

Nothing is ever deleted: duplicates go to inbox/_duplicates, unsupported
files to inbox/_rejected.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
import hashlib
import logging
from pathlib import Path
import re
import shutil
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.util import dt as dt_util

from .const import (
    ALLOWED_EXTENSIONS,
    DIR_DUPLICATES,
    DIR_INBOX,
    DIR_INVOICES,
    DIR_REJECTED,
    SCAN_RECHECK_SECONDS,
)
from .store import PassportStore

_LOGGER = logging.getLogger(__name__)

SHA_RE = re.compile(r"^[0-9a-f]{64}$")
_UNSAFE = re.compile(r"[^\w.\- ]+", re.UNICODE)


def safe_name(name: str, limit: int = 80) -> str:
    """Return a file name without path parts nor unsafe characters."""
    base = Path(name.replace("\\", "/")).name
    base = _UNSAFE.sub("_", base).strip(" .")
    if not base:
        base = "file"
    stem, dot, ext = base.rpartition(".")
    if not dot:
        return base[:limit]
    return f"{stem[: max(1, limit - len(ext) - 1)]}.{ext}"


def unique_path(folder: Path, name: str) -> Path:
    """Return a path in folder that does not exist yet."""
    candidate = folder / name
    stem, suffix = candidate.stem, candidate.suffix
    counter = 1
    while candidate.exists():
        candidate = folder / f"{stem}-{counter}{suffix}"
        counter += 1
    return candidate


def sha256_of(path: Path) -> str:
    """SHA-256 of a file, read by chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


@dataclass
class ScanReport:
    """Result of one scan or one upload."""

    imported: list[str] = field(default_factory=list)
    duplicates: list[str] = field(default_factory=list)
    rejected: list[str] = field(default_factory=list)
    waiting: int = 0
    at: str = ""

    def as_dict(self) -> dict[str, Any]:
        """Serialise for the panel."""
        return {
            "imported": self.imported,
            "duplicates": self.duplicates,
            "rejected": self.rejected,
            "waiting": self.waiting,
            "at": self.at,
        }


class InvoiceLibrary:
    """Files on disk + their index in the PassportStore."""

    def __init__(
        self,
        hass: HomeAssistant,
        store: PassportStore,
        base_path: str,
        size_warning_mb: int,
    ) -> None:
        """Initialise the library."""
        self.hass = hass
        self.store = store
        self.base = Path(base_path)
        self.inbox = self.base / DIR_INBOX
        self.invoices_dir = self.base / DIR_INVOICES
        self.duplicates_dir = self.inbox / DIR_DUPLICATES
        self.rejected_dir = self.inbox / DIR_REJECTED
        self.size_warning = size_warning_mb * 1024 * 1024
        self._pending: dict[str, tuple[int, float]] = {}
        self._lock = asyncio.Lock()
        self.last_report: ScanReport | None = None
        # Time of the next automatic scan (ISO, UTC), set by the setup
        self.next_scan_at: str | None = None

    # Disk helpers (run in the executor) ----------------------------------

    def ensure_dirs(self) -> None:
        """Create the folders and check that the base path is writable."""
        for folder in (
            self.inbox,
            self.invoices_dir,
            self.duplicates_dir,
            self.rejected_dir,
        ):
            folder.mkdir(parents=True, exist_ok=True)
        probe = self.base / ".device_passport_write_test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()

    def _list_inbox(self) -> dict[str, tuple[int, float]]:
        files: dict[str, tuple[int, float]] = {}
        for entry in self.inbox.iterdir():
            if not entry.is_file() or entry.name.startswith((".", "_", "~")):
                continue
            if entry.name.endswith((".part", ".tmp", ".crdownload")):
                continue
            stat = entry.stat()
            files[entry.name] = (stat.st_size, stat.st_mtime)
        return files

    def _inspect(self, name: str) -> tuple[str, str, int] | None:
        """Return (kind, sha, size) where kind is 'ok' or 'rejected'."""
        path = self.inbox / name
        if not path.is_file():
            return None
        size = path.stat().st_size
        if path.suffix.lower() not in ALLOWED_EXTENSIONS or size == 0:
            return ("rejected", "", size)
        return ("ok", sha256_of(path), size)

    def _move_aside(self, name: str, folder: Path) -> None:
        stamp = dt_util.now().strftime("%Y%m%d-%H%M%S")
        target = unique_path(folder, f"{stamp}-{safe_name(name)}")
        shutil.move(str(self.inbox / name), str(target))

    def _file_away(self, name: str, sha: str) -> str:
        now = dt_util.now()
        folder = self.invoices_dir / now.strftime("%Y")
        folder.mkdir(parents=True, exist_ok=True)
        target = unique_path(folder, f"{now.strftime('%Y%m%d')}-{sha[:8]}-{safe_name(name)}")
        shutil.move(str(self.inbox / name), str(target))
        return target.relative_to(self.base).as_posix()

    def _discard(self, relative: str) -> None:
        path = self.base / relative
        if path.is_file():
            stamp = dt_util.now().strftime("%Y%m%d-%H%M%S")
            target = unique_path(self.rejected_dir, f"{stamp}-{path.name}")
            shutil.move(str(path), str(target))

    def _existing_file(self, relative: str) -> Path | None:
        """Resolve a stored path; None if outside the base path or missing."""
        path = (self.base / relative).resolve()
        if not path.is_relative_to(self.base.resolve()) or not path.is_file():
            return None
        return path

    # Public API (event loop) --------------------------------------------

    async def async_file_path(self, sha: str) -> Path | None:
        """Absolute path of an indexed invoice that exists inside the base path.

        The record is read on the event loop; the path checks (resolve, is_file)
        touch the disk, which can be a slow network mount, so they run in the
        executor.
        """
        if not SHA_RE.match(sha):
            return None
        record = self.store.invoices.get(sha)
        if record is None:
            return None
        return await self.hass.async_add_executor_job(self._existing_file, record["path"])

    async def async_scan(self) -> ScanReport:
        """Scan the inbox; take only files that are stable since the last scan."""
        async with self._lock:
            listing = await self.hass.async_add_executor_job(self._list_inbox)
            ready = []
            waiting = 0
            for name, signature in listing.items():
                if self._pending.get(name) == signature:
                    ready.append(name)
                else:
                    waiting += 1
            self._pending = {name: sig for name, sig in listing.items() if name not in ready}
            report = await self._async_ingest(ready)
            report.waiting = waiting
            self.last_report = report
            return report

    async def async_scan_now(self, pause: float = SCAN_RECHECK_SECONDS) -> ScanReport:
        """Scan asked by the user: read the inbox twice, a few seconds apart.

        Files that did not change between the two readings are complete and taken
        at once; the others wait for the next automatic scan.
        """
        first = await self.async_scan()
        if not first.waiting:
            return first
        await asyncio.sleep(pause)
        second = await self.async_scan()
        second.imported = first.imported + second.imported
        second.duplicates = first.duplicates + second.duplicates
        second.rejected = first.rejected + second.rejected
        self.last_report = second
        return second

    async def async_ingest_now(self, names: list[str]) -> ScanReport:
        """Take files at once (complete uploads)."""
        async with self._lock:
            report = await self._async_ingest(names)
            for name in names:
                self._pending.pop(name, None)
            self.last_report = report
            return report

    async def _async_ingest(self, names: list[str]) -> ScanReport:
        report = ScanReport(at=dt_util.utcnow().isoformat())
        for name in names:
            try:
                inspected = await self.hass.async_add_executor_job(self._inspect, name)
                if inspected is None:
                    continue
                kind, sha, size = inspected
                if kind == "rejected":
                    await self.hass.async_add_executor_job(
                        self._move_aside, name, self.rejected_dir
                    )
                    report.rejected.append(name)
                    continue
                if sha in self.store.invoices:
                    await self.hass.async_add_executor_job(
                        self._move_aside, name, self.duplicates_dir
                    )
                    report.duplicates.append(name)
                    continue
                relative = await self.hass.async_add_executor_job(self._file_away, name, sha)
            except OSError as err:
                # Not a warning: Bug Beacon would turn it into a repair.
                _LOGGER.info("Could not take %s from the inbox: %s", name, err)
                continue
            self.store.add_invoice(
                {
                    "sha256": sha,
                    "filename": name,
                    "path": relative,
                    "size": size,
                    "large": size > self.size_warning,
                    "mime": ALLOWED_EXTENSIONS[Path(name).suffix.lower()],
                    "added_at": dt_util.utcnow().isoformat(),
                }
            )
            report.imported.append(name)
        return report

    async def async_discard(self, sha: str) -> None:
        """Move an invoice out of the library, to inbox/_rejected."""
        record = self.store.invoices.get(sha)
        if record is None:
            return
        await self.hass.async_add_executor_job(self._discard, record["path"])
        self.store.remove_invoice(sha)
