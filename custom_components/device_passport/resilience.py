"""What still works when Internet, Home Assistant or the local network fails.

Device Passport only keeps what the user says about each device (ecosystems,
remaining ways to use it). It never checks Internet, never talks to the devices
and is not an alarm: an automation asks, through the get_resilience action,
which devices are still usable during an outage.
"""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant, ServiceCall, ServiceResponse, SupportsResponse
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import area_registry as ar, device_registry as dr
import voluptuous as vol

from .const import DOMAIN, ECOSYSTEMS, OUTAGES, SERVICE_GET_RESILIENCE
from .runtime import get_runtime
from .store import is_manual

# Values of the "status" of a device for an outage
WORKS, LOST, DEGRADED, UNKNOWN, TO_CHECK = "works", "lost", "degraded", "unknown", "to_check"


def effective_ecosystems(
    device_id: str, passports: dict[str, Any], via: dict[str, str]
) -> list[dict[str, str]]:
    """Ecosystems of a device: its own, plus those inherited from its bridge."""
    passport = passports.get(device_id) or {}
    result = [{**item, "origin": "manual"} for item in passport.get("ecosystems", [])]
    parent = via.get(device_id)
    if parent and not passport.get("ecosystem_no_inherit"):
        for item in (passports.get(parent) or {}).get("ecosystems", []):
            if item.get("scope") == "bridge" and all(r["id"] != item["id"] for r in result):
                result.append({"id": item["id"], "scope": "inherited", "origin": parent})
    return result


def outage_status(passport: dict[str, Any], outage: str) -> tuple[str, list[str]]:
    """Status of a device for an outage, and the ways that remain to use it."""
    if outage == "internet":
        value = passport.get("offline_internet") or ""
        return (value or TO_CHECK), []
    access = passport.get("if_ha_down" if outage == "ha" else "if_lan_down")
    if access is None:
        return TO_CHECK, []
    return (WORKS if access else LOST), list(access)


def resilience_map(hass: HomeAssistant) -> dict[str, dict[str, Any]]:
    """For every passport: effective ecosystems and status for each outage."""
    data = get_runtime(hass)
    if data is None:
        return {}
    via = {
        device.id: device.via_device_id
        for device in dr.async_get(hass).devices.values()
        if device.via_device_id
    }
    passports = data.store.passports
    result: dict[str, dict[str, Any]] = {}
    for device_id, passport in passports.items():
        if is_manual(device_id) and passport.get("status", "owned") != "owned":
            continue  # wishes are not installed yet
        result[device_id] = {
            "ecosystems": effective_ecosystems(device_id, passports, via),
            **{
                outage: dict(
                    zip(("status", "access"), outage_status(passport, outage), strict=True)
                )
                for outage in OUTAGES
            },
        }
    return result


SERVICE_SCHEMA = vol.Schema(
    {
        vol.Required("outage"): vol.In(OUTAGES),
        vol.Optional("area"): str,
        vol.Optional("ecosystem"): vol.In(ECOSYSTEMS),
    }
)


async def _async_get_resilience(call: ServiceCall) -> ServiceResponse:
    hass = call.hass
    data = get_runtime(hass)
    if data is None:
        raise ServiceValidationError(translation_domain=DOMAIN, translation_key="not_loaded")
    outage: str = call.data["outage"]
    area_filter: str | None = call.data.get("area")
    ecosystem_filter: str | None = call.data.get("ecosystem")
    dev_reg = dr.async_get(hass)
    area_reg = ar.async_get(hass)
    devices: list[dict[str, Any]] = []
    counts = {WORKS: 0, LOST: 0, DEGRADED: 0, UNKNOWN: 0, TO_CHECK: 0}
    for device_id, info in resilience_map(hass).items():
        passport = data.store.passports[device_id]
        device = dev_reg.async_get(device_id)
        area_id = device.area_id if device else None
        area = area_reg.async_get_area(area_id) if area_id else None
        if area_filter and area_filter not in (area_id, area.name if area else None):
            continue
        ecosystems = [item["id"] for item in info["ecosystems"]]
        if ecosystem_filter and ecosystem_filter not in ecosystems:
            continue
        status = info[outage]["status"]
        counts[status] += 1
        devices.append(
            {
                "device_id": device_id,
                "name": (device.name_by_user or device.name)
                if device
                else passport["snapshot"].get("name", ""),
                "area": area.name if area else "",
                "product_type": passport.get("product_type", ""),
                "status": status,
                "access": info[outage]["access"],
                "ecosystems": ecosystems,
            }
        )
    devices.sort(key=lambda item: (item["status"], item["name"]))
    return {"outage": outage, "counts": counts, "devices": devices}


def async_register_services(hass: HomeAssistant) -> None:
    """Register the get_resilience action (once, in async_setup)."""
    hass.services.async_register(
        DOMAIN,
        SERVICE_GET_RESILIENCE,
        _async_get_resilience,
        schema=SERVICE_SCHEMA,
        supports_response=SupportsResponse.ONLY,
    )
