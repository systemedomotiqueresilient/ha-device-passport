"""Runtime data shared by the websocket API, the HTTP views and the setup."""

from __future__ import annotations

from dataclasses import dataclass

from homeassistant.config_entries import ConfigEntry, ConfigEntryState
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import issue_registry as ir

from .const import DOMAIN, ISSUE_TO_CLASSIFY
from .invoices import InvoiceLibrary
from .store import PassportStore


@dataclass
class DevicePassportData:
    """Objects living while the config entry is loaded."""

    store: PassportStore
    library: InvoiceLibrary


type DevicePassportConfigEntry = ConfigEntry[DevicePassportData]


@callback
def get_runtime(hass: HomeAssistant) -> DevicePassportData | None:
    """Runtime data of the (single) loaded entry, or None."""
    for entry in hass.config_entries.async_entries(DOMAIN):
        if entry.state is ConfigEntryState.LOADED:
            return entry.runtime_data
    return None


@callback
def update_classify_issue(hass: HomeAssistant, data: DevicePassportData) -> None:
    """Keep a repair open while some invoices are linked to no device."""
    count = len(data.store.unclassified())
    if count:
        ir.async_create_issue(
            hass,
            DOMAIN,
            ISSUE_TO_CLASSIFY,
            is_fixable=False,
            is_persistent=False,
            severity=ir.IssueSeverity.WARNING,
            translation_key=ISSUE_TO_CLASSIFY,
            translation_placeholders={"count": str(count)},
        )
    else:
        ir.async_delete_issue(hass, DOMAIN, ISSUE_TO_CLASSIFY)
