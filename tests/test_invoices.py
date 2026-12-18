"""Tests for the invoice library (inbox pipeline)."""

from __future__ import annotations

import hashlib
from pathlib import Path

from custom_components.device_passport.invoices import InvoiceLibrary, safe_name
from custom_components.device_passport.store import PassportStore


async def _library(hass, base: Path, size_warning_mb: int = 1) -> InvoiceLibrary:
    store = PassportStore(hass)
    await store.async_load()
    library = InvoiceLibrary(hass, store, str(base), size_warning_mb)
    await hass.async_add_executor_job(library.ensure_dirs)
    return library


def test_safe_name() -> None:
    """Path parts and unsafe characters are removed."""
    assert safe_name("../../etc/passwd") == "passwd"
    assert safe_name("C:\\Users\\me\\Facture été.pdf") == "Facture été.pdf"
    assert safe_name("a<b>|c.pdf") == "a_b_c.pdf"
    assert safe_name("...") == "file"
    assert len(safe_name("x" * 300 + ".pdf")) <= 80


async def test_scan_waits_for_a_stable_file(hass, tmp_path: Path) -> None:
    """A file is taken on the second scan, once unchanged."""
    library = await _library(hass, tmp_path)
    (library.inbox / "facture.pdf").write_bytes(b"%PDF-1.4 one")
    (library.inbox / ".hidden.pdf").write_bytes(b"x")
    (library.inbox / "copy.pdf.part").write_bytes(b"x")

    first = await library.async_scan()
    assert first.imported == []
    assert first.waiting == 1

    second = await library.async_scan()
    assert second.imported == ["facture.pdf"]
    sha = hashlib.sha256(b"%PDF-1.4 one").hexdigest()
    record = library.store.invoices[sha]
    assert record["path"].startswith("invoices/")
    assert (tmp_path / record["path"]).is_file()
    assert not (library.inbox / "facture.pdf").exists()
    assert await library.async_file_path(sha) == (tmp_path / record["path"]).resolve()


async def test_duplicates_and_rejected(hass, tmp_path: Path) -> None:
    """Same content goes to _duplicates; unsupported or empty files to _rejected."""
    library = await _library(hass, tmp_path)
    (library.inbox / "a.pdf").write_bytes(b"same")
    first = await library.async_ingest_now(["a.pdf"])
    assert first.imported == ["a.pdf"]

    (library.inbox / "b.PDF").write_bytes(b"same")
    (library.inbox / "notes.txt").write_text("hello")
    (library.inbox / "empty.png").write_bytes(b"")
    report = await library.async_ingest_now(["b.PDF", "notes.txt", "empty.png", "gone.pdf"])
    assert report.duplicates == ["b.PDF"]
    assert sorted(report.rejected) == ["empty.png", "notes.txt"]
    assert len(list(library.duplicates_dir.iterdir())) == 1
    assert len(list(library.rejected_dir.iterdir())) == 2
    assert len(library.store.invoices) == 1


async def test_large_flag_and_discard(hass, tmp_path: Path) -> None:
    """Large files are accepted but flagged; discard moves the file aside."""
    library = await _library(hass, tmp_path, size_warning_mb=1)
    (library.inbox / "scan.jpg").write_bytes(b"0" * (1024 * 1024 + 1))
    await library.async_ingest_now(["scan.jpg"])
    sha, record = next(iter(library.store.invoices.items()))
    assert record["large"] is True
    assert record["mime"] == "image/jpeg"

    await library.async_discard(sha)
    assert sha not in library.store.invoices
    assert len(list(library.rejected_dir.iterdir())) == 1
    await library.async_discard(sha)  # unknown: nothing happens


async def test_file_path_refuses_bad_input(hass, tmp_path: Path) -> None:
    """Only indexed invoices inside the base path are served."""
    library = await _library(hass, tmp_path)
    assert await library.async_file_path("not-a-sha") is None
    assert await library.async_file_path("a" * 64) is None
    library.store.invoices["b" * 64] = {"path": "../../outside.pdf"}
    assert await library.async_file_path("b" * 64) is None
    library.store.invoices["c" * 64] = {"path": "invoices/2026/missing.pdf"}
    assert await library.async_file_path("c" * 64) is None
