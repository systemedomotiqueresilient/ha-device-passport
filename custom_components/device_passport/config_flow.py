"""Config flow for Device Passport."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlowWithReload,
)
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers import selector
import voluptuous as vol

from .const import (
    CONF_SCAN_INTERVAL,
    CONF_SIZE_WARNING,
    CONF_STORAGE_PATH,
    DEFAULT_SCAN_INTERVAL,
    DEFAULT_SHARE_PATH,
    DEFAULT_SIZE_WARNING,
    DOMAIN,
    MAX_SCAN_INTERVAL,
    MAX_SIZE_WARNING,
    MIN_SCAN_INTERVAL,
    MIN_SIZE_WARNING,
    PANEL_TITLE,
)


async def async_default_storage_path(hass: HomeAssistant) -> str:
    """/share/device_passport when /share exists (HAOS, Supervised).

    The check touches the disk, so it runs in the executor.
    """
    if await hass.async_add_executor_job(os.path.isdir, "/share"):
        return DEFAULT_SHARE_PATH
    return hass.config.path("device_passport_files")


def check_storage_path(path: str) -> str | None:
    """Return an error key, or None if the folder can be used."""
    folder = Path(path)
    if not folder.is_absolute():
        return "not_absolute"
    try:
        folder.mkdir(parents=True, exist_ok=True)
        probe = folder / ".device_passport_write_test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
    except OSError:
        return "not_writable"
    return None


def _schema(defaults: dict[str, Any]) -> vol.Schema:
    return vol.Schema(
        {
            vol.Required(
                CONF_STORAGE_PATH, default=defaults[CONF_STORAGE_PATH]
            ): selector.TextSelector(),
            vol.Required(
                CONF_SCAN_INTERVAL, default=defaults[CONF_SCAN_INTERVAL]
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(
                    min=MIN_SCAN_INTERVAL,
                    max=MAX_SCAN_INTERVAL,
                    step=1,
                    unit_of_measurement="min",
                    mode=selector.NumberSelectorMode.BOX,
                )
            ),
            vol.Required(
                CONF_SIZE_WARNING, default=defaults[CONF_SIZE_WARNING]
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(
                    min=MIN_SIZE_WARNING,
                    max=MAX_SIZE_WARNING,
                    step=1,
                    unit_of_measurement="MB",
                    mode=selector.NumberSelectorMode.BOX,
                )
            ),
        }
    )


def _normalise(user_input: dict[str, Any]) -> dict[str, Any]:
    return {
        CONF_STORAGE_PATH: str(user_input[CONF_STORAGE_PATH]).strip().rstrip("/") or "/",
        CONF_SCAN_INTERVAL: int(user_input[CONF_SCAN_INTERVAL]),
        CONF_SIZE_WARNING: int(user_input[CONF_SIZE_WARNING]),
    }


class DevicePassportConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle the config flow."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Choose where the invoice files go."""
        errors: dict[str, str] = {}
        if user_input is not None:
            options = _normalise(user_input)
            error = await self.hass.async_add_executor_job(
                check_storage_path, options[CONF_STORAGE_PATH]
            )
            if error is None:
                return self.async_create_entry(title=PANEL_TITLE, data={}, options=options)
            errors[CONF_STORAGE_PATH] = error
        defaults = user_input or {
            CONF_STORAGE_PATH: await async_default_storage_path(self.hass),
            CONF_SCAN_INTERVAL: DEFAULT_SCAN_INTERVAL,
            CONF_SIZE_WARNING: DEFAULT_SIZE_WARNING,
        }
        return self.async_show_form(step_id="user", data_schema=_schema(defaults), errors=errors)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> DevicePassportOptionsFlow:
        """Options flow."""
        return DevicePassportOptionsFlow()


class DevicePassportOptionsFlow(OptionsFlowWithReload):
    """Change the folder, the scan interval or the size warning."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Manage the options."""
        errors: dict[str, str] = {}
        if user_input is not None:
            options = _normalise(user_input)
            error = await self.hass.async_add_executor_job(
                check_storage_path, options[CONF_STORAGE_PATH]
            )
            if error is None:
                return self.async_create_entry(data=options)
            errors[CONF_STORAGE_PATH] = error
        defaults = user_input or {
            CONF_STORAGE_PATH: self.config_entry.options[CONF_STORAGE_PATH],
            CONF_SCAN_INTERVAL: self.config_entry.options.get(
                CONF_SCAN_INTERVAL, DEFAULT_SCAN_INTERVAL
            ),
            CONF_SIZE_WARNING: self.config_entry.options.get(
                CONF_SIZE_WARNING, DEFAULT_SIZE_WARNING
            ),
        }
        return self.async_show_form(step_id="init", data_schema=_schema(defaults), errors=errors)
