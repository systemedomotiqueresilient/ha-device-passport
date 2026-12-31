"""Metadata storage for Device Passport (passports and invoice index).

Only light metadata lives here (in .storage, so it is always part of the
Home Assistant backup). The invoice files themselves live in the storage
path chosen by the user (by default /share/device_passport).
"""

from __future__ import annotations

from datetime import date
import re
from typing import Any
from urllib.parse import urlparse
import uuid

from homeassistant.core import HomeAssistant
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from .const import (
    COMMUNICATION_VALUES,
    COMPAT_ECOSYSTEMS,
    COMPAT_WAYS,
    ECOSYSTEM_SCOPES,
    ECOSYSTEMS,
    HA_DOWN_ACCESS,
    LAN_DOWN_ACCESS,
    LEGACY_LOCAL_CONTROL,
    MANUAL_PREFIX,
    MANUAL_STATUSES,
    MAX_REPLACES,
    OFFLINE_INTERNET_VALUES,
    PRODUCT_TYPES,
    STORAGE_KEY,
    STORAGE_VERSION,
    WIRING_VALUES,
)

MAX_TEXT = 200
MAX_NOTES = 5000
MAX_LINKS = 20
CURRENCY_RE = re.compile(r"^[A-Z]{3}$")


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


def clean_currency(value: Any) -> str:
    """Return an ISO 4217 code (EUR, USD…) or an empty string (= Home Assistant's)."""
    text = clean_text(value, 10).upper()
    if text and not CURRENCY_RE.match(text):
        raise PassportError("invalid_currency")
    return text


def is_manual(passport_id: str) -> bool:
    """True for a passport of hardware Home Assistant does not know."""
    return passport_id.startswith(MANUAL_PREFIX)


def _clean_merchant_links(raw: Any) -> list[dict[str, Any]]:
    links = []
    for link in (raw or [])[:MAX_LINKS]:
        url = clean_url(link.get("url"))
        if not url:
            continue
        links.append(
            {
                "variant": clean_text(link.get("variant")),
                "label": clean_text(link.get("label")),
                "url": url,
                "price": clean_number(link.get("price")),
                "date": clean_date(link.get("date")),
            }
        )
    return links


def _clean_manufacturer_links(fields: dict[str, Any]) -> list[dict[str, str]]:
    raw = list(fields.get("manufacturer_links") or [])
    # 0.1.x sent a single manufacturer_url
    if fields.get("manufacturer_url"):
        raw.insert(0, {"variant": "", "url": fields["manufacturer_url"]})
    links: list[dict[str, str]] = []
    for link in raw[:MAX_LINKS]:
        url = clean_url(link.get("url"))
        if url and all(existing["url"] != url for existing in links):
            links.append({"variant": clean_text(link.get("variant")), "url": url})
    return links


def clean_passport(fields: dict[str, Any], manual: bool = False) -> dict[str, Any]:
    """Validate and normalise the editable fields of a passport."""
    communication = []
    for item in fields.get("communication") or []:
        value = clean_choice(item, COMMUNICATION_VALUES)
        if value not in communication:
            communication.append(value)
    product_type = clean_choice(fields.get("product_type") or "", PRODUCT_TYPES)
    cleaned: dict[str, Any] = {
        "product_type": product_type,
        "product_type_text": clean_text(fields.get("product_type_text"))
        if product_type == "other"
        else "",
        "purchase_date": clean_date(fields.get("purchase_date")),
        "shop": clean_text(fields.get("shop")),
        "price": clean_number(fields.get("price")),
        "currency": clean_currency(fields.get("currency")),
        "warranty_end": clean_date(fields.get("warranty_end")),
        "serial": clean_text(fields.get("serial")),
        "manufacturer_links": _clean_manufacturer_links(fields),
        "merchant_links": _clean_merchant_links(fields.get("merchant_links")),
        "wiring": clean_choice(fields.get("wiring") or "", WIRING_VALUES),
        "min_load_w": clean_number(fields.get("min_load_w")),
        "bypass_required": bool(fields.get("bypass_required")),
        "communication": communication,
        "compatibility": _clean_compatibility(fields.get("compatibility")),
        "ecosystems": _clean_ecosystems(fields.get("ecosystems")),
        "ecosystem_no_inherit": bool(fields.get("ecosystem_no_inherit")),
        "ecosystem_checked": clean_date(fields.get("ecosystem_checked")),
        "offline_internet": clean_choice(
            fields.get("offline_internet") or "", OFFLINE_INTERNET_VALUES
        ),
        "reflash_possible": bool(fields.get("reflash_possible")),
        "if_ha_down": _clean_access(fields.get("if_ha_down"), HA_DOWN_ACCESS),
        "if_lan_down": _clean_access(fields.get("if_lan_down"), LAN_DOWN_ACCESS),
        "notes": clean_text(fields.get("notes"), MAX_NOTES),
        "replaces": _clean_ids(fields.get("replaces")),
    }
    if manual:
        name = clean_text(fields.get("name"))
        if not name:
            raise PassportError("name_required")
        cleaned.update(
            {
                "manual": True,
                "name": name,
                "manufacturer": clean_text(fields.get("manufacturer")),
                "model": clean_text(fields.get("model")),
                "parent": clean_text(fields.get("parent"), 64),
                "status": clean_choice(fields.get("status") or "owned", MANUAL_STATUSES),
            }
        )
        if cleaned["status"] != "owned":
            cleaned["parent"] = ""  # a wish is not an accessory yet
    return cleaned


def _clean_ecosystems(raw: Any) -> list[dict[str, str]]:
    """Ecosystems a device is exposed to by itself (HomeKit through its bridge…)."""
    result: list[dict[str, str]] = []
    for item in raw or []:
        ecosystem = clean_choice(item.get("id"), ECOSYSTEMS)
        scope = clean_choice(item.get("scope") or "direct", ECOSYSTEM_SCOPES)
        if all(existing["id"] != ecosystem for existing in result):
            result.append({"id": ecosystem, "scope": scope})
    return result


def _clean_compatibility(raw: Any) -> list[dict[str, str]]:
    """What the product sheet announces: ecosystem and way (native, Matter, bridge, none)."""
    result: list[dict[str, str]] = []
    for item in raw or []:
        ecosystem = clean_choice(item.get("id"), COMPAT_ECOSYSTEMS)
        way = clean_choice(item.get("via"), COMPAT_WAYS)
        if all(existing["id"] != ecosystem for existing in result):
            result.append({"id": ecosystem, "via": way})
    return result


def _clean_access(raw: Any, allowed: tuple[str, ...]) -> list[str] | None:
    """None = not filled in; [] = filled in, nothing left (Home Assistant only)."""
    if raw is None:
        return None
    result: list[str] = []
    for item in raw:
        value = clean_choice(item, allowed)
        if value not in result:
            result.append(value)
    return result


def _clean_ids(raw: Any) -> list[str]:
    ids: list[str] = []
    for item in (raw or [])[:MAX_REPLACES]:
        value = clean_text(item, 64)
        if value and value not in ids:
            ids.append(value)
    return ids


def normalize_passport(passport: dict[str, Any]) -> dict[str, Any]:
    """Bring a stored passport (0.1.x or later) to the current shape. Idempotent."""
    defaults = {**clean_passport({}), "invoices": [], "snapshot": {}}
    result = {**defaults, **passport}
    if passport.get("manufacturer_url"):
        result["manufacturer_links"] = [
            {"variant": "", "url": passport["manufacturer_url"]},
            *[
                link
                for link in passport.get("manufacturer_links", [])
                if link.get("url") != passport["manufacturer_url"]
            ],
        ]
    result.pop("manufacturer_url", None)
    # 0.1/0.2 "local control" becomes "without Internet"
    legacy = result.pop("local_control", "")
    if legacy and not passport.get("offline_internet"):
        result["offline_internet"] = LEGACY_LOCAL_CONTROL[legacy]
        result["reflash_possible"] = legacy == "after_flash"
    result["merchant_links"] = [
        {"variant": "", **link} for link in result.get("merchant_links") or []
    ]
    return result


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
        self.passports = {
            key: normalize_passport(value) for key, value in data.get("passports", {}).items()
        }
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
        """Create or update a passport of a Home Assistant device. Raises PassportError."""
        cleaned = clean_passport(fields)
        passport = self._ensure_passport(device_id, snapshot)
        passport.update(cleaned)
        self.schedule_save()
        return passport

    def create_manual(self, fields: dict[str, Any]) -> str:
        """Create a passport for hardware Home Assistant does not know. Returns its id."""
        cleaned = clean_passport(fields, manual=True)
        passport_id = f"{MANUAL_PREFIX}{uuid.uuid4().hex[:12]}"
        passport = self._ensure_passport(passport_id, None)
        passport.update(cleaned)
        passport["snapshot"] = _manual_snapshot(cleaned)
        self.schedule_save()
        return passport_id

    def save_manual(self, passport_id: str, fields: dict[str, Any]) -> dict[str, Any]:
        """Update a manual passport. Raises PassportError."""
        passport = self.passports.get(passport_id)
        if passport is None or not is_manual(passport_id):
            raise PassportError("passport_not_found")
        cleaned = clean_passport(fields, manual=True)
        passport.update(cleaned)
        passport["snapshot"] = _manual_snapshot(cleaned)
        passport["updated_at"] = dt_util.utcnow().isoformat()
        self.schedule_save()
        return passport

    def adopt(self, manual_id: str, device_id: str, snapshot: dict[str, Any]) -> dict[str, Any]:
        """Turn a manual passport (owned hardware or wish) into the passport of a HA device.

        Used when the device it describes appears in Home Assistant. Purchase, links,
        notes and invoices move; the hand-entered identity is replaced by the device's.
        """
        if manual_id not in self.passports or not is_manual(manual_id):
            raise PassportError("passport_not_found")
        if device_id in self.passports:
            raise PassportError("target_has_passport")
        passport = self.passports.pop(manual_id)
        for key in ("manual", "name", "manufacturer", "model", "parent", "status"):
            passport.pop(key, None)
        passport["snapshot"] = snapshot
        passport["updated_at"] = dt_util.utcnow().isoformat()
        self.passports[device_id] = passport
        for other in self.passports.values():
            if manual_id in other.get("replaces", []):
                other["replaces"] = [
                    device_id if item == manual_id else item for item in other["replaces"]
                ]
        self.schedule_save()
        return passport

    def accessories(self, device_id: str) -> list[str]:
        """Manual passports attached to a device."""
        return [
            key
            for key, passport in self.passports.items()
            if is_manual(key) and passport.get("parent") == device_id
        ]

    def orphans(self, known_device_ids: set[str]) -> list[str]:
        """Passports of Home Assistant devices that no longer exist."""
        return [key for key in self.passports if not is_manual(key) and key not in known_device_ids]

    def delete_passport(self, device_id: str) -> None:
        """Delete a passport. Linked invoices stay in the index (unclassified)."""
        if self.passports.pop(device_id, None) is not None:
            self.schedule_save()

    def reattach(self, old_device_id: str, new_device_id: str, snapshot: dict) -> None:
        """Move a passport to another device (re-paired module), with its accessories."""
        if old_device_id not in self.passports or is_manual(old_device_id):
            raise PassportError("passport_not_found")
        if new_device_id in self.passports:
            raise PassportError("target_has_passport")
        passport = self.passports.pop(old_device_id)
        passport["snapshot"] = snapshot
        passport["updated_at"] = dt_util.utcnow().isoformat()
        self.passports[new_device_id] = passport
        for key in self.accessories(old_device_id):
            self.passports[key]["parent"] = new_device_id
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

    def link_invoice(self, device_id: str, sha: str, snapshot: dict | None) -> None:
        """Link an invoice to a device (creates the passport if needed) or a manual passport."""
        if sha not in self.invoices:
            raise PassportError("invoice_not_found")
        if is_manual(device_id) and device_id not in self.passports:
            raise PassportError("passport_not_found")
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


def _manual_snapshot(cleaned: dict[str, Any]) -> dict[str, str]:
    return {
        "name": cleaned["name"],
        "manufacturer": cleaned["manufacturer"],
        "model": cleaned["model"],
        "model_id": "",
    }
