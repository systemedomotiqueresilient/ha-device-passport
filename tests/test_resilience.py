"""Tests for 0.3.0: ecosystems, outages, get_resilience action."""

from __future__ import annotations

from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import area_registry as ar, device_registry as dr
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.device_passport.const import DOMAIN
from custom_components.device_passport.devices import suggest_offline_internet
from custom_components.device_passport.resilience import effective_ecosystems, outage_status
from custom_components.device_passport.store import (
    PassportError,
    clean_passport,
    normalize_passport,
)


def test_offline_internet_suggestion() -> None:
    """Prefilled from the iot_class of the integrations."""
    assert suggest_offline_internet(["local_polling", "local_push"]) == "works"
    assert suggest_offline_internet(["cloud_polling"]) == "lost"
    assert suggest_offline_internet(["local_push", "cloud_push"]) == "unknown"
    assert suggest_offline_internet([None]) == ""


def test_fields_and_legacy_local_control() -> None:
    """Ecosystems, outage fields; 0.2 local control becomes without Internet."""
    cleaned = clean_passport(
        {
            "ecosystems": [{"id": "homekit", "scope": "bridge"}, {"id": "homekit"}],
            "if_ha_down": ["apple_home", "physical", "physical"],
            "if_lan_down": [],
        }
    )
    assert cleaned["ecosystems"] == [{"id": "homekit", "scope": "bridge"}]
    assert cleaned["if_ha_down"] == ["apple_home", "physical"]
    assert cleaned["if_lan_down"] == []
    assert clean_passport({})["if_ha_down"] is None
    for bad in (
        {"ecosystems": [{"id": "zigbee"}]},
        {"if_ha_down": ["siri"]},
        {"offline_internet": "maybe"},
    ):
        with pytest.raises(PassportError):
            clean_passport(bad)
    assert normalize_passport({"local_control": "local"})["offline_internet"] == "works"
    flashed = normalize_passport({"local_control": "after_flash"})
    assert flashed["offline_internet"] == "lost"
    assert flashed["reflash_possible"] is True
    assert "local_control" not in flashed
    kept = normalize_passport({"local_control": "local", "offline_internet": "degraded"})
    assert kept["offline_internet"] == "degraded"


def test_inheritance_and_status() -> None:
    """A device behind a bridge inherits its bridge ecosystems, unless excluded."""
    passports = {
        "hue": {
            "ecosystems": [{"id": "homekit", "scope": "bridge"}, {"id": "alexa", "scope": "direct"}]
        },
        "bulb": {"ecosystems": []},
        "other": {"ecosystems": [], "ecosystem_no_inherit": True},
    }
    via = {"bulb": "hue", "other": "hue", "lamp": "hue"}
    assert effective_ecosystems("bulb", passports, via) == [
        {"id": "homekit", "scope": "inherited", "origin": "hue"}
    ]
    assert effective_ecosystems("other", passports, via) == []
    assert effective_ecosystems("lamp", passports, via)[0]["id"] == "homekit"
    assert outage_status({"offline_internet": ""}, "internet") == ("to_check", [])
    assert outage_status({"offline_internet": "works"}, "internet") == ("works", [])
    assert outage_status({"if_ha_down": None}, "ha") == ("to_check", [])
    assert outage_status({"if_ha_down": []}, "ha") == ("lost", [])
    assert outage_status({"if_lan_down": ["physical"]}, "lan") == ("works", ["physical"])


async def test_get_resilience_action(hass, loaded_entry, hass_ws_client) -> None:
    """The action lists what works during an outage, filtered by area and ecosystem."""
    entry = MockConfigEntry(domain="hue")
    entry.add_to_hass(hass)
    kitchen = ar.async_get(hass).async_create("Cuisine")
    registry = dr.async_get(hass)
    bridge = registry.async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={("hue", "b")}, name="Pont Hue"
    )
    bulb = registry.async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={("hue", "l")},
        name="Ampoule",
        via_device=("hue", "b"),
    )
    registry.async_update_device(bulb.id, area_id=kitchen.id)
    plug = registry.async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={("hue", "p")}, name="Prise"
    )
    store = loaded_entry.runtime_data.store
    store.save_passport(
        bridge.id,
        {"ecosystems": [{"id": "homekit", "scope": "bridge"}], "if_ha_down": ["apple_home"]},
        {"name": "Pont Hue"},
    )
    store.save_passport(
        bulb.id,
        {"if_ha_down": ["apple_home", "voice"], "offline_internet": "works"},
        {"name": "Ampoule"},
    )
    store.save_passport(plug.id, {"if_ha_down": []}, {"name": "Prise"})
    store.create_manual({"name": "Envie", "status": "wish", "if_ha_down": []})

    result = await hass.services.async_call(
        DOMAIN, "get_resilience", {"outage": "ha"}, blocking=True, return_response=True
    )
    assert result["counts"]["works"] == 2
    assert result["counts"]["lost"] == 1
    assert [d["name"] for d in result["devices"]] == ["Prise", "Ampoule", "Pont Hue"]
    lost = result["devices"][0]
    assert lost["status"] == "lost"

    result = await hass.services.async_call(
        DOMAIN,
        "get_resilience",
        {"outage": "internet", "area": "Cuisine"},
        blocking=True,
        return_response=True,
    )
    assert [d["name"] for d in result["devices"]] == ["Ampoule"]
    assert result["devices"][0]["ecosystems"] == ["homekit"]

    result = await hass.services.async_call(
        DOMAIN,
        "get_resilience",
        {"outage": "lan", "ecosystem": "homekit"},
        blocking=True,
        return_response=True,
    )
    assert {d["name"] for d in result["devices"]} == {"Ampoule", "Pont Hue"}
    assert result["counts"]["to_check"] == 2

    client = await hass_ws_client(hass)
    await client.send_json_auto_id({"type": f"{DOMAIN}/data"})
    data = (await client.receive_json())["result"]
    assert data["resilience"][bulb.id]["ha"]["status"] == "works"
    assert len(data["resilience"]) == 3  # the wish is not installed yet
    device = next(d for d in data["devices"] if d["id"] == bulb.id)
    assert device["via_device_id"] == bridge.id

    await hass.config_entries.async_unload(loaded_entry.entry_id)
    with pytest.raises(ServiceValidationError):
        await hass.services.async_call(
            DOMAIN, "get_resilience", {"outage": "ha"}, blocking=True, return_response=True
        )
