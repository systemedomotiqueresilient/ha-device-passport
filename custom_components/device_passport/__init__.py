"""Device Passport: an enhanced identity card for every device of Home Assistant.

Purchase date, shop, warranty, links, wiring, communication, and invoices
shared between devices (stored once, linked many times).
"""

from __future__ import annotations

from datetime import timedelta
import logging
from pathlib import Path

from homeassistant.components import frontend, panel_custom
from homeassistant.components.http import StaticPathConfig
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers import config_validation as cv, issue_registry as ir
from homeassistant.helpers.event import async_track_time_interval
from homeassistant.helpers.typing import ConfigType
from homeassistant.util import dt as dt_util

from . import websocket_api
from .const import (
    CONF_SCAN_INTERVAL,
    CONF_SIZE_WARNING,
    CONF_STORAGE_PATH,
    DATA_GLOBAL,
    DEFAULT_SCAN_INTERVAL,
    DEFAULT_SIZE_WARNING,
    DOMAIN,
    ISSUE_TO_CLASSIFY,
    PANEL_ELEMENT,
    PANEL_ICON,
    PANEL_TITLE,
    PANEL_URL_PATH,
    STATIC_URL,
    VERSION,
)
from .http import InvoiceView, UploadView
from .invoices import InvoiceLibrary
from .resilience import async_register_services
from .runtime import DevicePassportConfigEntry, DevicePassportData, update_classify_issue
from .store import PassportStore

_LOGGER = logging.getLogger(__name__)

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Register what lives for the whole HA session (once)."""
    websocket_api.async_register(hass)
    async_register_services(hass)
    hass.http.register_view(UploadView())
    hass.http.register_view(InvoiceView())
    await hass.http.async_register_static_paths(
        [StaticPathConfig(STATIC_URL, str(Path(__file__).parent / "frontend"), cache_headers=False)]
    )
    hass.data[DATA_GLOBAL] = True
    return True


async def async_setup_entry(hass: HomeAssistant, entry: DevicePassportConfigEntry) -> bool:
    """Set up Device Passport from a config entry."""
    store = PassportStore(hass)
    await store.async_load()
    library = InvoiceLibrary(
        hass,
        store,
        entry.options[CONF_STORAGE_PATH],
        entry.options.get(CONF_SIZE_WARNING, DEFAULT_SIZE_WARNING),
    )
    try:
        await hass.async_add_executor_job(library.ensure_dirs)
    except OSError as err:
        # A NAS mount may come up after HA: retry later.
        raise ConfigEntryNotReady(
            translation_domain=DOMAIN,
            translation_key="storage_unavailable",
            translation_placeholders={"path": str(library.base), "error": str(err)},
        ) from err

    data = DevicePassportData(store=store, library=library)
    entry.runtime_data = data

    interval = timedelta(minutes=entry.options.get(CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL))

    async def _scan(_now=None) -> None:
        library.next_scan_at = (dt_util.utcnow() + interval).isoformat()
        await library.async_scan()
        update_classify_issue(hass, data)

    entry.async_on_unload(async_track_time_interval(hass, _scan, interval))
    entry.async_create_background_task(hass, _scan(), f"{DOMAIN}_first_scan")

    await panel_custom.async_register_panel(
        hass,
        frontend_url_path=PANEL_URL_PATH,
        webcomponent_name=PANEL_ELEMENT,
        sidebar_title=PANEL_TITLE,
        sidebar_icon=PANEL_ICON,
        module_url=f"{STATIC_URL}/device-passport-panel.js?v={VERSION}",
        require_admin=True,
        config={"version": VERSION},
    )
    entry.async_on_unload(_remove_panel(hass))
    update_classify_issue(hass, data)
    return True


@callback
def _remove_panel(hass: HomeAssistant):
    @callback
    def _remove() -> None:
        frontend.async_remove_panel(hass, PANEL_URL_PATH, warn_if_unknown=False)

    return _remove


async def async_unload_entry(hass: HomeAssistant, entry: DevicePassportConfigEntry) -> bool:
    """Unload a config entry."""
    await entry.runtime_data.store.async_save_now()
    return True


async def async_remove_entry(hass: HomeAssistant, entry: DevicePassportConfigEntry) -> None:
    """Removal: the passports (.storage) and the invoice files are kept.

    They belong to the user; adding the integration again finds them back.
    """
    ir.async_delete_issue(hass, DOMAIN, ISSUE_TO_CLASSIFY)
