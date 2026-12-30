"""Diagnostics: counts only, no personal data (no shop, price, link or file name)."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant

from .const import VERSION
from .runtime import DevicePassportConfigEntry
from .store import is_manual


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: DevicePassportConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    data = entry.runtime_data
    report = data.library.last_report
    return {
        "version": VERSION,
        "options": dict(entry.options),
        "passports": len(data.store.passports),
        "manual_passports": sum(1 for key in data.store.passports if is_manual(key)),
        "invoices": len(data.store.invoices),
        "unclassified": len(data.store.unclassified()),
        "large_invoices": sum(1 for r in data.store.invoices.values() if r.get("large")),
        "last_scan": {
            "at": report.at,
            "imported": len(report.imported),
            "duplicates": len(report.duplicates),
            "rejected": len(report.rejected),
            "waiting": report.waiting,
        }
        if report
        else None,
    }
