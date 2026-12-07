"""Fixtures for Device Passport tests."""

from __future__ import annotations

from pathlib import Path

import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.device_passport.const import (
    CONF_SCAN_INTERVAL,
    CONF_SIZE_WARNING,
    CONF_STORAGE_PATH,
    DOMAIN,
)


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Enable custom integrations in every test."""
    return


@pytest.fixture
def storage_path(tmp_path: Path) -> Path:
    """A writable folder for the invoices."""
    return tmp_path / "device_passport"


@pytest.fixture
def config_entry(storage_path: Path) -> MockConfigEntry:
    """A config entry pointing at the temporary folder."""
    return MockConfigEntry(
        domain=DOMAIN,
        title="Device Passport",
        data={},
        options={
            CONF_STORAGE_PATH: str(storage_path),
            CONF_SCAN_INTERVAL: 5,
            CONF_SIZE_WARNING: 1,
        },
    )


@pytest.fixture
async def loaded_entry(hass, config_entry):
    """Set up the integration."""
    config_entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()
    return config_entry
