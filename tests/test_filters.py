"""Tests for the internal filters (what is hidden automatically)."""

from __future__ import annotations

from homeassistant.helpers import device_registry as dr
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.device_passport.const import DOMAIN
from custom_components.device_passport.filters import builtin_reason, visibility


def test_builtin_rules_on_real_examples() -> None:
    """Cases taken from a real installation."""
    # Network probes and software
    assert builtin_reason("", "", ["ping"]) == "network"
    assert builtin_reason("", "", ["wake_on_lan"]) == "network"
    assert builtin_reason("Home Assistant", "Backup storage location", ["synology_dsm"]) == (
        "software"
    )
    assert builtin_reason("Zigbee2MQTT", "Bridge", ["mqtt"]) == "software"
    assert builtin_reason("Open Meteo", "Marine Weather API", ["outdoor_brief"]) == "software"
    assert builtin_reason("GuiPoM", "Sentinel", ["sentinel"]) == "software"
    assert builtin_reason("", "", ["partition_map"]) == "software"
    # Virtual
    assert builtin_reason("QEMU", "QEMU HARDDISK", ["partition_map"]) == "virtual"
    assert builtin_reason("OpenMediaVault", "QEMU Virtual CPU version 2.5+", ["omv"]) == "virtual"
    assert builtin_reason("", "Node", ["proxmoxve"]) is None  # physical host
    assert builtin_reason("Proxmox", "LXC", ["proxmoxve"]) == "virtual"
    assert builtin_reason("OpenMediaVault", "cifs", ["omv"]) == "software"
    assert builtin_reason("", "", ["ping", "wake_on_lan"]) == "network"
    assert builtin_reason("", "", ["ping", "adguard"]) == "software"
    # Real hardware stays visible
    assert builtin_reason("SONOFF", "Contact sensor", ["mqtt"]) is None
    assert builtin_reason("Synology", "DS216se", ["synology_dsm"]) is None
    assert builtin_reason("Unknown", "CT240BX500SSD1", ["synology_dsm"]) is None
    assert builtin_reason("Nabu Casa", "Home Assistant Connect ZBT-2", ["zha"]) is None
    assert builtin_reason("", "", []) is None
    # Unknown custom integration: its manifest type decides; MQTT stays hardware
    assert builtin_reason("X", "Y", ["new_cloud_service"], {"new_cloud_service": "service"}) == (
        "software"
    )
    assert builtin_reason("X", "Y", ["new_hub"], {"new_hub": "hub"}) is None
    assert builtin_reason("SONOFF", "SNZB-02P", ["mqtt"], {"mqtt": "service"}) is None
    # A host seen by ping AND by a hardware integration stays visible
    assert builtin_reason("Meross", "mss210-un", ["ping", "meross_lan"]) is None


def _device(**kwargs) -> dict:
    return {"id": "d1", "manufacturer": "", "model": "", "integrations": ["ping"], **kwargs}


def test_precedence() -> None:
    """Passport, then device choice, then integration choice, then built-in rules."""
    empty = {"devices": {}, "domains": {}}
    assert visibility(_device(), False, empty) == (True, "network")
    assert visibility(_device(), True, empty) == (False, None)

    assert visibility(_device(), False, {"devices": {"d1": "show"}}) == (False, None)
    hidden_sonoff = _device(integrations=["mqtt"], manufacturer="SONOFF")
    assert visibility(hidden_sonoff, False, {"devices": {"d1": "hide"}}) == (True, "user_device")

    assert visibility(hidden_sonoff, False, {"domains": {"mqtt": "hide"}}) == (
        True,
        "user_integration",
    )
    assert visibility(_device(), False, {"domains": {"ping": "show"}}) == (False, None)
    # Hide wins over show between two integrations
    both = _device(integrations=["ping", "mqtt"])
    assert visibility(both, False, {"domains": {"ping": "show", "mqtt": "hide"}}) == (
        True,
        "user_integration",
    )


async def test_visibility_command(hass, loaded_entry, hass_ws_client) -> None:
    """Hide a device, an integration, then go back to automatic."""
    ping_entry = MockConfigEntry(domain="ping")
    ping_entry.add_to_hass(hass)
    host = dr.async_get(hass).async_get_or_create(
        config_entry_id=ping_entry.entry_id, identifiers={("ping", "nas.local")}, name="nas.local"
    )
    zha_entry = MockConfigEntry(domain="zha")
    zha_entry.add_to_hass(hass)
    sensor = dr.async_get(hass).async_get_or_create(
        config_entry_id=zha_entry.entry_id,
        identifiers={("zha", "x")},
        name="Porte",
        manufacturer="Aqara",
    )
    client = await hass_ws_client(hass)

    async def devices() -> dict:
        await client.send_json_auto_id({"type": f"{DOMAIN}/data"})
        return {d["id"]: d for d in (await client.receive_json())["result"]["devices"]}

    listed = await devices()
    assert listed[host.id]["hidden"] is True
    assert listed[host.id]["hidden_reason"] == "network"
    assert listed[sensor.id]["hidden"] is False

    for msg in (
        {"device_id": sensor.id, "mode": "hide"},
        {"domain": "ping", "mode": "show"},
    ):
        await client.send_json_auto_id({"type": f"{DOMAIN}/visibility", **msg})
        assert (await client.receive_json())["success"]
    listed = await devices()
    assert listed[sensor.id]["hidden_reason"] == "user_device"
    assert listed[host.id]["hidden"] is False

    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/visibility", "device_id": sensor.id, "mode": "auto"}
    )
    assert (await client.receive_json())["success"]
    await client.send_json_auto_id({"type": f"{DOMAIN}/visibility", "mode": "hide"})
    assert (await client.receive_json())["error"]["code"] == "invalid_choice"
    assert (await devices())[sensor.id]["hidden"] is False
    assert loaded_entry.runtime_data.store.visibility == {
        "devices": {},
        "domains": {"ping": "show"},
    }
