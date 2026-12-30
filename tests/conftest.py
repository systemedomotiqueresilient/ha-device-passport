"""Fixtures for Device Passport tests."""

from __future__ import annotations

import asyncio
import builtins
import os
from pathlib import Path
import sys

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


# --------------------------------------------------------------------------
# Guard: no disk access from Device Passport code on the event loop.
# Lesson of the catalog review of 0.1.0: /share may be a slow network mount,
# so every stat, listdir, open… must run in the executor. A call made from the
# integration's code in the event loop thread fails the test.

_GUARDED = ("stat", "lstat", "listdir", "scandir", "mkdir", "rename", "replace", "unlink")
_PACKAGE = str(Path(__file__).resolve().parent.parent / "custom_components" / "device_passport")
_STDLIB = str(Path(os.__file__).parent)


def _called_from_integration_on_loop() -> bool:
    """True when the first caller outside the standard library is the integration."""
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return False  # executor thread or plain sync code: allowed
    frame = sys._getframe(2)
    # Skip pathlib, posixpath, shutil…: the caller that counts is the first one
    # outside the standard library (the integration, or a tool such as coverage).
    while frame is not None and frame.f_code.co_filename.startswith(_STDLIB):
        frame = frame.f_back
    return frame is not None and frame.f_code.co_filename.startswith(_PACKAGE)


@pytest.fixture(autouse=True)
def no_disk_access_on_event_loop(monkeypatch):
    """Fail the test if the integration touches the disk in the event loop."""
    violations: list[str] = []

    def wrap(name, original):
        def guarded(*args, **kwargs):
            if _called_from_integration_on_loop():
                violations.append(f"{name}{args[:1]}")
            return original(*args, **kwargs)

        return guarded

    for name in _GUARDED:
        monkeypatch.setattr(os, name, wrap(name, getattr(os, name)))
    monkeypatch.setattr(builtins, "open", wrap("open", builtins.open))
    yield violations
    assert not violations, f"Disk access on the event loop: {violations}"
