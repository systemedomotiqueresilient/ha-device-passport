"""Read Home Assistant's device registry for the panel (read only)."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.helpers import (
    area_registry as ar,
    device_registry as dr,
    entity_registry as er,
)
from homeassistant.loader import async_get_loaded_integration

from .const import DOMAIN
from .filters import visibility

# Integration domain -> communication value
DOMAIN_COMMUNICATION = {
    "zha": "zigbee",
    "zwave_js": "zwave",
    "esphome": "wifi",
    "shelly": "wifi",
    "tasmota": "wifi",
    "wled": "wifi",
    "tplink": "wifi",
    "knx": "knx",
    "modbus": "modbus",
    "bluetooth": "bluetooth",
    "bthome": "bluetooth",
    "xiaomi_ble": "bluetooth",
    "switchbot": "bluetooth",
    "otbr": "thread",
}


def suggest_communication(device: dr.DeviceEntry, domains: list[str]) -> list[str]:
    """Guess the communication modes from the integrations and connections."""
    found: list[str] = []

    def add(value: str) -> None:
        if value not in found:
            found.append(value)

    for domain in domains:
        if domain in DOMAIN_COMMUNICATION:
            add(DOMAIN_COMMUNICATION[domain])
        if domain == "mqtt" and any(
            "zigbee2mqtt" in str(ident).lower() for ident in device.identifiers
        ):
            add("zigbee")
    for conn_type, _ in device.connections:
        if conn_type == dr.CONNECTION_ZIGBEE:
            add("zigbee")
        elif conn_type == dr.CONNECTION_BLUETOOTH:
            add("bluetooth")
    return found


def device_domains(hass: HomeAssistant, device: dr.DeviceEntry) -> list[str]:
    """Integration domains of the config entries of a device."""
    domains = []
    for entry_id in device.config_entries:
        entry = hass.config_entries.async_get_entry(entry_id)
        if entry and entry.domain not in domains:
            domains.append(entry.domain)
    return domains


def integration_types(hass: HomeAssistant, domains: list[str]) -> dict[str, str | None]:
    """integration_type of each domain from its manifest (None if unknown)."""
    return {domain: info[1] for domain, info in _manifests(hass, domains).items()}


def suggest_offline_internet(iot_classes: list[str | None]) -> str:
    """Prefill "without Internet" from the iot_class of the device's integrations.

    The iot_class is declared for a whole integration, not for one device: this is
    only a suggestion, always editable.
    """
    known = [value for value in iot_classes if value]
    if not known:
        return ""
    if all(value.startswith("local") for value in known):
        return "works"
    if all(value.startswith("cloud") for value in known):
        return "lost"
    return "unknown"


def integration_names(hass: HomeAssistant, domains: list[str]) -> dict[str, str]:
    """Display name of each domain from its manifest ("Shelly" for shelly)."""
    return {domain: info[0] for domain, info in _manifests(hass, domains).items()}


def integration_iot_classes(hass: HomeAssistant, domains: list[str]) -> list[str | None]:
    """iot_class of each domain (local_polling, cloud_push…), None if unknown."""
    return [info[2] for info in _manifests(hass, domains).values()]


def _manifests(
    hass: HomeAssistant, domains: list[str]
) -> dict[str, tuple[str, str | None, str | None]]:
    result: dict[str, tuple[str, str | None, str | None]] = {}
    for domain in domains:
        try:
            integration = async_get_loaded_integration(hass, domain)
            result[domain] = (
                integration.name or domain,
                integration.integration_type,
                integration.iot_class,
            )
        except Exception:
            # An unknown domain must not break the list.
            result[domain] = (domain, None, None)
    return result


def suggest_product_type(entity_domains: set[str], is_hub: bool) -> str:
    """Guess the product type from the entities of a device (a suggestion only)."""
    if is_hub:
        return "bridge"
    for domains, product_type in (
        ({"climate", "water_heater"}, "heating"),
        ({"cover"}, "shutter"),
        ({"camera"}, "camera"),
        ({"media_player"}, "media"),
        ({"light"}, "bulb"),
        ({"switch"}, "plug"),
        ({"event"}, "button"),
    ):
        if entity_domains & domains:
            return product_type
    if entity_domains and entity_domains <= {"sensor", "binary_sensor"}:
        return "sensor"
    return ""


def snapshot(device: dr.DeviceEntry) -> dict[str, Any]:
    """What we keep of the device, to recognise a passport left orphan."""
    return {
        "name": device.name_by_user or device.name or "",
        "manufacturer": device.manufacturer or "",
        "model": device.model or "",
        "model_id": device.model_id or "",
    }


def list_devices(
    hass: HomeAssistant,
    passports: dict[str, Any] | None = None,
    settings: dict[str, dict[str, str]] | None = None,
) -> list[dict[str, Any]]:
    """Every device of Home Assistant, with what the internal filters decide."""
    passports = passports or {}
    settings = settings or {}
    dev_reg = dr.async_get(hass)
    area_reg = ar.async_get(hass)
    entity_domains: dict[str, set[str]] = {}
    for entity in er.async_get(hass).entities.values():
        if entity.device_id:
            entity_domains.setdefault(entity.device_id, set()).add(entity.domain)
    hubs = {device.via_device_id for device in dev_reg.devices.values() if device.via_device_id}
    devices = []
    for device in dev_reg.devices.values():
        if device.entry_type is dr.DeviceEntryType.SERVICE:
            continue
        domains = device_domains(hass, device)
        if domains == [DOMAIN]:
            continue
        area = area_reg.async_get_area(device.area_id) if device.area_id else None
        item = {
            "id": device.id,
            **snapshot(device),
            "area": area.name if area else "",
            "serial_number": device.serial_number or "",
            "sw_version": device.sw_version or "",
            "hw_version": device.hw_version or "",
            "integrations": domains,
            "integration_types": integration_types(hass, domains),
            "integration_names": integration_names(hass, domains),
            "suggested_product_type": suggest_product_type(
                entity_domains.get(device.id, set()), device.id in hubs
            ),
            "suggested_communication": suggest_communication(device, domains),
            "suggested_offline_internet": suggest_offline_internet(
                integration_iot_classes(hass, domains)
            ),
            "via_device_id": device.via_device_id or "",
            "area_id": device.area_id or "",
            "disabled": device.disabled_by is not None,
        }
        item["hidden"], item["hidden_reason"] = visibility(item, device.id in passports, settings)
        devices.append(item)
    devices.sort(key=lambda item: item["name"].casefold())
    return devices


def get_device(hass: HomeAssistant, device_id: str) -> dr.DeviceEntry | None:
    """Device entry by id."""
    return dr.async_get(hass).async_get(device_id)
