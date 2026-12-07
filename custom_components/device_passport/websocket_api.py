"""WebSocket commands used by the panel. All of them are for administrators."""

from __future__ import annotations

from typing import Any

from homeassistant.components import websocket_api
from homeassistant.core import HomeAssistant, callback
import voluptuous as vol

from .const import DOMAIN, VERSION
from .devices import get_device, list_devices, snapshot
from .runtime import DevicePassportData, get_runtime, update_classify_issue
from .store import PassportError

SHA = vol.All(str, vol.Match(r"^[0-9a-f]{64}$"))


@callback
def async_register(hass: HomeAssistant) -> None:
    """Register the commands (once)."""
    for command in (
        ws_data,
        ws_save,
        ws_delete,
        ws_link,
        ws_unlink,
        ws_scan,
        ws_discard,
        ws_reattach,
        ws_visibility,
    ):
        websocket_api.async_register_command(hass, command)


def _runtime(
    connection: websocket_api.ActiveConnection, msg: dict[str, Any], hass: HomeAssistant
) -> DevicePassportData | None:
    data = get_runtime(hass)
    if data is None:
        connection.send_error(msg["id"], "not_loaded", "Device Passport is not loaded")
    return data


def _device_or_error(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict[str, Any],
    device_id: str,
):
    device = get_device(hass, device_id)
    if device is None:
        connection.send_error(msg["id"], "device_not_found", "Unknown device")
    return device


def _payload(hass: HomeAssistant, data: DevicePassportData) -> dict[str, Any]:
    devices = list_devices(hass, data.store.passports, data.store.visibility)
    known = {device["id"] for device in devices}
    library = data.library
    invoices = [
        {**record, "linked": data.store.invoice_links(sha)}
        for sha, record in data.store.invoices.items()
    ]
    invoices.sort(key=lambda item: item["added_at"], reverse=True)
    return {
        "version": VERSION,
        "devices": devices,
        "passports": data.store.passports,
        "orphans": [device_id for device_id in data.store.passports if device_id not in known],
        "invoices": invoices,
        "unclassified": data.store.unclassified(),
        "visibility": data.store.visibility,
        "settings": {
            "storage_path": str(library.base),
            "inbox": str(library.inbox),
        },
        "last_report": library.last_report.as_dict() if library.last_report else None,
    }


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/data"})
@websocket_api.require_admin
@callback
def ws_data(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Everything the panel needs."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    connection.send_result(msg["id"], _payload(hass, data))


@websocket_api.websocket_command(
    {
        vol.Required("type"): f"{DOMAIN}/save",
        vol.Required("device_id"): str,
        vol.Required("passport"): dict,
    }
)
@websocket_api.require_admin
@callback
def ws_save(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Create or update a passport."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    if (device := _device_or_error(hass, connection, msg, msg["device_id"])) is None:
        return
    try:
        passport = data.store.save_passport(device.id, msg["passport"], snapshot(device))
    except PassportError as err:
        connection.send_error(msg["id"], str(err.args[0]), str(err.args[0]))
        return
    connection.send_result(msg["id"], passport)


@websocket_api.websocket_command(
    {vol.Required("type"): f"{DOMAIN}/delete", vol.Required("device_id"): str}
)
@websocket_api.require_admin
@callback
def ws_delete(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Delete a passport (invoices stay, unclassified if no longer linked)."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    data.store.delete_passport(msg["device_id"])
    update_classify_issue(hass, data)
    connection.send_result(msg["id"])


@websocket_api.websocket_command(
    {
        vol.Required("type"): f"{DOMAIN}/link",
        vol.Required("device_id"): str,
        vol.Required("sha256"): SHA,
    }
)
@websocket_api.require_admin
@callback
def ws_link(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Link an invoice to a device. One file, as many devices as needed."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    if (device := _device_or_error(hass, connection, msg, msg["device_id"])) is None:
        return
    try:
        data.store.link_invoice(device.id, msg["sha256"], snapshot(device))
    except PassportError as err:
        connection.send_error(msg["id"], str(err.args[0]), str(err.args[0]))
        return
    update_classify_issue(hass, data)
    connection.send_result(msg["id"])


@websocket_api.websocket_command(
    {
        vol.Required("type"): f"{DOMAIN}/unlink",
        vol.Required("device_id"): str,
        vol.Required("sha256"): SHA,
    }
)
@websocket_api.require_admin
@callback
def ws_unlink(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Unlink an invoice from a device."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    data.store.unlink_invoice(msg["device_id"], msg["sha256"])
    update_classify_issue(hass, data)
    connection.send_result(msg["id"])


@websocket_api.websocket_command({vol.Required("type"): f"{DOMAIN}/scan"})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_scan(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Scan the inbox now. A file still being copied waits for the next scan."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    report = await data.library.async_scan()
    update_classify_issue(hass, data)
    connection.send_result(msg["id"], report.as_dict())


@websocket_api.websocket_command(
    {vol.Required("type"): f"{DOMAIN}/discard", vol.Required("sha256"): SHA}
)
@websocket_api.require_admin
@websocket_api.async_response
async def ws_discard(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Set aside an unclassified invoice (moved to inbox/_rejected, not deleted)."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    if data.store.invoice_links(msg["sha256"]):
        connection.send_error(msg["id"], "invoice_linked", "Invoice still linked")
        return
    await data.library.async_discard(msg["sha256"])
    update_classify_issue(hass, data)
    connection.send_result(msg["id"])


@websocket_api.websocket_command(
    {
        vol.Required("type"): f"{DOMAIN}/reattach",
        vol.Required("from_device_id"): str,
        vol.Required("to_device_id"): str,
    }
)
@websocket_api.require_admin
@callback
def ws_reattach(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Move an orphan passport to a device (module paired again)."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    if (device := _device_or_error(hass, connection, msg, msg["to_device_id"])) is None:
        return
    try:
        data.store.reattach(msg["from_device_id"], device.id, snapshot(device))
    except PassportError as err:
        connection.send_error(msg["id"], str(err.args[0]), str(err.args[0]))
        return
    connection.send_result(msg["id"])


@websocket_api.websocket_command(
    {
        vol.Required("type"): f"{DOMAIN}/visibility",
        vol.Exclusive("device_id", "target"): str,
        vol.Exclusive("domain", "target"): str,
        vol.Required("mode"): vol.In(["show", "hide", "auto"]),
    }
)
@websocket_api.require_admin
@callback
def ws_visibility(hass: HomeAssistant, connection, msg: dict[str, Any]) -> None:
    """Show or hide a device, or every device of an integration (auto = built-in rules)."""
    if (data := _runtime(connection, msg, hass)) is None:
        return
    if "device_id" in msg:
        data.store.set_visibility("devices", msg["device_id"], msg["mode"])
    elif "domain" in msg:
        data.store.set_visibility("domains", msg["domain"], msg["mode"])
    else:
        connection.send_error(msg["id"], "invalid_choice", "device_id or domain required")
        return
    connection.send_result(msg["id"])
