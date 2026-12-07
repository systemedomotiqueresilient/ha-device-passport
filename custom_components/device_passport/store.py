"""Metadata storage for Device Passport (passports and invoice index).

Only light metadata lives here (in .storage, so it is always part of the
Home Assistant backup). The invoice files themselves live in the storage
path chosen by the user (by default /share/device_passport).
"""

from __future__ import annotations

from datetime import date
from typing import Any
from urllib.parse import urlparse

from homeassistant.core import HomeAssistant
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from .const import (
    COMMUNICATION_VALUES,
    LOCAL_CONTROL_VALUES,
    STORAGE_KEY,
    STORAGE_VERSION,
    WIRING_VALUES,
)

MAX_TEXT = 200
MAX_NOTES = 5000
MAX_LINKS = 20


class PassportError(ValueError):
    """Raised when passport data is invalid. args[0] is a translation key."""


def clean_text(value: Any, limit: int = MAX_TEXT) -> str:
    """Return a stripped string, cut to the limit."""
    if value is None:
        return ""
    return str(value).strip()[:limit]


def clean_date(value: Any) -> str:
    """Return an ISO date (YYYY-MM-DD) or an empty string."""
    text = clean_text(value, 10)
    if not text:
        return ""
    try:
        return date.fromisoformat(text).isoformat()
    except ValueError as err:
        raise PassportError("invalid_date") from err


def clean_url(value: Any) -> str:
    """Return an http(s) URL or an empty string. Other schemes are refused."""
    text = clean_text(value, 2000)
    if not text:
        return ""
    parsed = urlparse(text)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise PassportError("invalid_url")
    return text


def clean_number(value: Any) -> float | None:
    """Return a positive number or None."""
    if value in (None, ""):
        return None
    try:
        number = float(str(value).replace(",", "."))
    except ValueError as err:
        raise PassportError("invalid_number") from err
    if number < 0:
        raise PassportError("invalid_number")
    return round(number, 2)


def clean_choice(value: Any, allowed: tuple[str, ...]) -> str:
    """Return the value if allowed, else refuse it."""
    text = clean_text(value, 50)
    if text not in allowed:
        raise PassportError("invalid_choice")
    return text


def clean_passport(fields: dict[str, Any]) -> dict[str, Any]:
    """Validate and normalise the editable fields of a passport."""
    links = []
    for link in (fields.get("merchant_links") or [])[:MAX_LINKS]:
        url = clean_url(link.get("url"))
        if not url:
            continue
        links.append(
            {
                "label": clean_text(link.get("label")),
                "url": url,
                "price": clean_number(link.get("price")),
                "date": clean_date(link.get("date")),
            }
        )
    communication = []
    for item in fields.get("communication") or []:
        value = clean_choice(item, COMMUNICATION_VALUES)
        if value not in communication:
            communication.append(value)
    return {
        "purchase_date": clean_date(fields.get("purchase_date")),
        "shop": clean_text(fields.get("shop")),
        "price": clean_number(fields.get("price")),
        "warranty_end": clean_date(fields.get("warranty_end")),
        "serial": clean_text(fields.get("serial")),
        "manufacturer_url": clean_url(fields.get("manufacturer_url")),
        "merchant_links": links,
        "wiring": clean_choice(fields.get("wiring") or "", WIRING_VALUES),
        "min_load_w": clean_number(fields.get("min_load_w")),
        "bypass_required": bool(fields.get("bypass_required")),
        "communication": communication,
        "local_control": clean_choice(fields.get("local_control") or "", LOCAL_CONTROL_VALUES),
        "notes": clean_text(fields.get("notes"), MAX_NOTES),
    }


class PassportStore:
    """Passports keyed by HA device id, and the invoice index keyed by SHA-256."""

    def __init__(self, hass: HomeAssistant) -> None:
        """Initialise the store."""
        self._store: Store[dict[str, Any]] = Store(hass, STORAGE_VERSION, STORAGE_KEY)
        self.passports: dict[str, dict[str, Any]] = {}
        self.invoices: dict[str, dict[str, Any]] = {}
        self.visibility: dict[str, dict[str, str]] = {"devices": {}, "domains": {}}

    async def async_load(self) -> None:
        """Load data from disk."""
        data = await self._store.async_load() or {}
        self.passports = data.get("passports", {})
        self.invoices = data.get("invoices", {})
        visibility = data.get("visibility", {})
        self.visibility = {
            "devices": dict(visibility.get("devices", {})),
            "domains": dict(visibility.get("domains", {})),
        }

    def _data_to_save(self) -> dict[str, Any]:
        return {
            "passports": self.passports,
            "invoices": self.invoices,
            "visibility": self.visibility,
        }

    def schedule_save(self) -> None:
        """Save soon (debounced)."""
        self._store.async_delay_save(self._data_to_save, 1)

    async def async_save_now(self) -> None:
        """Save immediately (used on unload)."""
        await self._store.async_save(self._data_to_save())

    # Passports -----------------------------------------------------------

    def _ensure_passport(self, device_id: str, snapshot: dict[str, Any] | None) -> dict[str, Any]:
        passport = self.passports.get(device_id)
        if passport is None:
            passport = {
                **clean_passport({}),
                "invoices": [],
                "snapshot": {},
                "created_at": dt_util.utcnow().isoformat(),
            }
            self.passports[device_id] = passport
        if snapshot:
            passport["snapshot"] = snapshot
        passport["updated_at"] = dt_util.utcnow().isoformat()
        return passport

    def save_passport(
        self, device_id: str, fields: dict[str, Any], snapshot: dict[str, Any]
    ) -> dict[str, Any]:
        """Create or update a passport. Raises PassportError on bad data."""
        cleaned = clean_passport(fields)
        passport = self._ensure_passport(device_id, snapshot)
        passport.update(cleaned)
        self.schedule_save()
        return passport

    def delete_passport(self, device_id: str) -> None:
        """Delete a passport. Linked invoices stay in the index (unclassified)."""
        if self.passports.pop(device_id, None) is not None:
            self.schedule_save()

    def reattach(self, old_device_id: str, new_device_id: str, snapshot: dict) -> None:
        """Move a passport to another device (re-paired module)."""
        if old_device_id not in self.passports:
            raise PassportError("passport_not_found")
        if new_device_id in self.passports:
            raise PassportError("target_has_passport")
        passport = self.passports.pop(old_device_id)
        passport["snapshot"] = snapshot
        passport["updated_at"] = dt_util.utcnow().isoformat()
        self.passports[new_device_id] = passport
        self.schedule_save()

    def set_visibility(self, kind: str, key: str, mode: str) -> None:
        """Remember the user's choice: kind 'devices' or 'domains', mode show/hide/auto."""
        if kind not in ("devices", "domains") or mode not in ("show", "hide", "auto"):
            raise PassportError("invalid_choice")
        if mode == "auto":
            self.visibility[kind].pop(key, None)
        else:
            self.visibility[kind][key] = mode
        self.schedule_save()

    # Invoices ------------------------------------------------------------

    def add_invoice(self, record: dict[str, Any]) -> None:
        """Add an invoice to the index."""
        self.invoices[record["sha256"]] = record
        self.schedule_save()

    def remove_invoice(self, sha: str) -> dict[str, Any] | None:
        """Remove an invoice from the index and from every passport."""
        record = self.invoices.pop(sha, None)
        for passport in self.passports.values():
            if sha in passport.get("invoices", []):
                passport["invoices"].remove(sha)
        self.schedule_save()
        return record

    def link_invoice(self, device_id: str, sha: str, snapshot: dict) -> None:
        """Link an invoice to a device (creates the passport if needed)."""
        if sha not in self.invoices:
            raise PassportError("invoice_not_found")
        passport = self._ensure_passport(device_id, snapshot)
        if sha not in passport["invoices"]:
            passport["invoices"].append(sha)
        self.schedule_save()

    def unlink_invoice(self, device_id: str, sha: str) -> None:
        """Unlink an invoice from a device. The file is kept."""
        passport = self.passports.get(device_id)
        if passport and sha in passport.get("invoices", []):
            passport["invoices"].remove(sha)
            self.schedule_save()

    def invoice_links(self, sha: str) -> list[str]:
        """Device ids linked to an invoice."""
        return [
            device_id
            for device_id, passport in self.passports.items()
            if sha in passport.get("invoices", [])
        ]

    def unclassified(self) -> list[str]:
        """Invoices linked to no device."""
        linked = {sha for passport in self.passports.values() for sha in passport["invoices"]}
        return [sha for sha in self.invoices if sha not in linked]
