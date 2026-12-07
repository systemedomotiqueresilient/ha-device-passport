"""Tests for setup, unload, the panel and diagnostics."""

from __future__ import annotations

from pathlib import Path

from homeassistant.config_entries import ConfigEntryState
from homeassistant.helpers import device_registry as dr, issue_registry as ir
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.device_passport.const import (
    CONF_STORAGE_PATH,
    DOMAIN,
    ISSUE_TO_CLASSIFY,
    PANEL_URL_PATH,
)
from custom_components.device_passport.devices import suggest_communication
from custom_components.device_passport.diagnostics import (
    async_get_config_entry_diagnostics,
)
from custom_components.device_passport.runtime import update_classify_issue


async def test_setup_and_unload(hass, loaded_entry, storage_path: Path) -> None:
    """Folders, panel and unload."""
    assert loaded_entry.state is ConfigEntryState.LOADED
    assert (storage_path / "inbox" / "_duplicates").is_dir()
    assert (storage_path / "invoices").is_dir()
    assert PANEL_URL_PATH in hass.data["frontend_panels"]

    assert await hass.config_entries.async_unload(loaded_entry.entry_id)
    await hass.async_block_till_done()
    assert loaded_entry.state is ConfigEntryState.NOT_LOADED
    assert PANEL_URL_PATH not in hass.data["frontend_panels"]

    await hass.config_entries.async_remove(loaded_entry.entry_id)
    await hass.async_block_till_done()


async def test_storage_unavailable_retries(hass, tmp_path: Path) -> None:
    """An unwritable folder (NAS not mounted yet) means setup retry."""
    blocker = tmp_path / "file"
    blocker.write_text("x")
    entry = MockConfigEntry(domain=DOMAIN, options={CONF_STORAGE_PATH: str(blocker / "sub")})
    entry.add_to_hass(hass)
    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.state is ConfigEntryState.SETUP_RETRY


async def test_first_scan_and_issue(hass, config_entry, storage_path: Path) -> None:
    """Invoices linked to no device open a repair; diagnostics count them."""
    (storage_path / "inbox").mkdir(parents=True)
    (storage_path / "inbox" / "facture.pdf").write_bytes(b"pdf")
    config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()

    library = config_entry.runtime_data.library
    await library.async_scan()  # second scan: the file is stable
    update_classify_issue(hass, config_entry.runtime_data)
    issue = ir.async_get(hass).async_get_issue(DOMAIN, ISSUE_TO_CLASSIFY)
    assert issue is not None
    assert issue.translation_placeholders == {"count": "1"}

    diag = await async_get_config_entry_diagnostics(hass, config_entry)
    assert diag["invoices"] == 1
    assert diag["unclassified"] == 1
    assert diag["last_scan"]["imported"] == 1


async def test_suggest_communication(hass) -> None:
    """Communication is guessed from integrations and connections."""
    entry = MockConfigEntry(domain="mqtt")
    entry.add_to_hass(hass)
    device = dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={("mqtt", "zigbee2mqtt_0x00158d0001")},
        connections={(dr.CONNECTION_BLUETOOTH, "AA:BB:CC:DD:EE:FF")},
    )
    assert suggest_communication(device, ["mqtt"]) == ["zigbee", "bluetooth"]
    assert suggest_communication(device, ["zwave_js"]) == ["zwave", "bluetooth"]
