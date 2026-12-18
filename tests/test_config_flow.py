"""Tests for the config and options flows."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResultType

from custom_components.device_passport.config_flow import async_default_storage_path
from custom_components.device_passport.const import (
    CONF_SCAN_INTERVAL,
    CONF_SIZE_WARNING,
    CONF_STORAGE_PATH,
    DEFAULT_SHARE_PATH,
    DOMAIN,
)


def _input(path: str) -> dict:
    return {CONF_STORAGE_PATH: path, CONF_SCAN_INTERVAL: 5, CONF_SIZE_WARNING: 10}


async def test_user_flow(hass, tmp_path: Path) -> None:
    """A writable absolute folder creates the entry."""
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], _input("relative/path")
    )
    assert result["errors"] == {CONF_STORAGE_PATH: "not_absolute"}

    blocker = tmp_path / "a_file"
    blocker.write_text("x")
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], _input(str(blocker / "sub"))
    )
    assert result["errors"] == {CONF_STORAGE_PATH: "not_writable"}

    target = tmp_path / "invoices"
    result = await hass.config_entries.flow.async_configure(result["flow_id"], _input(f"{target}/"))
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["options"][CONF_STORAGE_PATH] == str(target)
    assert target.is_dir()
    await hass.async_block_till_done()

    again = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert again["type"] is FlowResultType.ABORT
    assert again["reason"] == "single_instance_allowed"


async def test_options_flow(hass, loaded_entry, tmp_path: Path) -> None:
    """Options are validated, saved, and the entry reloads."""
    result = await hass.config_entries.options.async_init(loaded_entry.entry_id)
    assert result["type"] is FlowResultType.FORM

    result = await hass.config_entries.options.async_configure(result["flow_id"], _input("nope"))
    assert result["errors"] == {CONF_STORAGE_PATH: "not_absolute"}

    new_path = tmp_path / "elsewhere"
    result = await hass.config_entries.options.async_configure(
        result["flow_id"],
        {CONF_STORAGE_PATH: str(new_path), CONF_SCAN_INTERVAL: 10, CONF_SIZE_WARNING: 20},
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert loaded_entry.options[CONF_SCAN_INTERVAL] == 10
    assert (new_path / "inbox").is_dir()


async def test_default_folder(hass) -> None:
    """/share/device_passport when /share exists, else a folder in the config dir."""
    with patch("custom_components.device_passport.config_flow.os.path.isdir", return_value=True):
        assert await async_default_storage_path(hass) == DEFAULT_SHARE_PATH
    with patch("custom_components.device_passport.config_flow.os.path.isdir", return_value=False):
        assert await async_default_storage_path(hass) == hass.config.path("device_passport_files")
