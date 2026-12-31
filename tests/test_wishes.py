"""Tests for 0.3.0: wishes, replaced devices, moving a passport to a device."""

from __future__ import annotations

import hashlib

from homeassistant.helpers import device_registry as dr
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.device_passport.const import DOMAIN
from custom_components.device_passport.store import PassportError, PassportStore, clean_passport


def test_wish_fields() -> None:
    """A wish is not an accessory; replaced ids are cleaned and deduplicated."""
    cleaned = clean_passport(
        {
            "name": "Shelly Fil Pilote Gen4",
            "status": "wish",
            "parent": "dev1",
            "replaces": ["dev2", "dev2", "", "dev3"],
        },
        manual=True,
    )
    assert cleaned["status"] == "wish"
    assert cleaned["parent"] == ""
    assert cleaned["replaces"] == ["dev2", "dev3"]
    assert clean_passport({"name": "x"}, manual=True)["status"] == "owned"
    with pytest.raises(PassportError):
        clean_passport({"name": "x", "status": "maybe"}, manual=True)


async def test_adopt_in_the_store(hass) -> None:
    """A wish bought and paired becomes the passport of the device, replaces follow."""
    store = PassportStore(hass)
    await store.async_load()
    wish = store.create_manual(
        {"name": "Shelly", "status": "wish", "shop": "Domadoo", "replaces": ["heatzy"]}
    )
    other = store.create_manual({"name": "Autre envie", "status": "wish", "replaces": [wish]})
    store.save_passport("taken", {}, {"name": "Taken"})
    with pytest.raises(PassportError):
        store.adopt(wish, "taken", {})
    with pytest.raises(PassportError):
        store.adopt("taken", "dev9", {})
    passport = store.adopt(wish, "shelly-dev", {"name": "Shelly Pilot Wire"})
    assert wish not in store.passports
    assert passport["shop"] == "Domadoo"
    assert passport["replaces"] == ["heatzy"]
    for key in ("manual", "name", "status", "parent"):
        assert key not in passport
    assert store.passports[other]["replaces"] == ["shelly-dev"]


async def test_wish_api(hass, loaded_entry, hass_ws_client) -> None:
    """Create a wish that replaces a device, link an invoice, move it to the new device."""
    entry = MockConfigEntry(domain="zha")
    entry.add_to_hass(hass)
    registry = dr.async_get(hass)
    heatzy = registry.async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={("zha", "h")}, name="Heatzy"
    )
    shelly = registry.async_get_or_create(
        config_entry_id=entry.entry_id, identifiers={("zha", "s")}, name="Shelly"
    )
    client = await hass_ws_client(hass)

    await client.send_json_auto_id(
        {
            "type": f"{DOMAIN}/manual_create",
            "passport": {"name": "Shelly", "status": "wish", "replaces": ["nothing"]},
        }
    )
    assert (await client.receive_json())["error"]["code"] == "replaces_not_found"
    await client.send_json_auto_id(
        {
            "type": f"{DOMAIN}/manual_create",
            "passport": {"name": "Shelly", "status": "wish", "replaces": [heatzy.id]},
        }
    )
    wish = (await client.receive_json())["result"]["id"]

    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/save", "device_id": heatzy.id, "passport": {"replaces": ["gone"]}}
    )
    assert (await client.receive_json())["error"]["code"] == "replaces_not_found"

    library = loaded_entry.runtime_data.library
    (library.inbox / "shelly.pdf").write_bytes(b"%PDF shelly")
    await library.async_ingest_now(["shelly.pdf"])
    sha = hashlib.sha256(b"%PDF shelly").hexdigest()
    await client.send_json_auto_id({"type": f"{DOMAIN}/link", "device_id": wish, "sha256": sha})
    assert (await client.receive_json())["success"]

    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/adopt", "manual_id": wish, "device_id": "nope"}
    )
    assert not (await client.receive_json())["success"]
    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/adopt", "manual_id": "manual_x", "device_id": shelly.id}
    )
    assert (await client.receive_json())["error"]["code"] == "passport_not_found"
    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/adopt", "manual_id": wish, "device_id": shelly.id}
    )
    assert (await client.receive_json())["result"] == {"device_id": shelly.id}

    await client.send_json_auto_id({"type": f"{DOMAIN}/data"})
    data = (await client.receive_json())["result"]
    assert wish not in data["passports"]
    assert data["passports"][shelly.id]["invoices"] == [sha]
    assert data["passports"][shelly.id]["replaces"] == [heatzy.id]
    assert next(i for i in data["invoices"] if i["sha256"] == sha)["linked"] == [shelly.id]


def test_announced_compatibility() -> None:
    """A wish keeps what the product sheet announces, one way per ecosystem."""
    cleaned = clean_passport(
        {
            "compatibility": [
                {"id": "apple_home", "via": "matter"},
                {"id": "apple_home", "via": "native"},
                {"id": "alexa", "via": "none"},
            ]
        }
    )
    assert cleaned["compatibility"] == [
        {"id": "apple_home", "via": "matter"},
        {"id": "alexa", "via": "none"},
    ]
    assert clean_passport({})["compatibility"] == []
    for bad in (
        {"compatibility": [{"id": "homekit", "via": "native"}]},
        {"compatibility": [{"id": "alexa", "via": "cloud"}]},
    ):
        with pytest.raises(PassportError):
            clean_passport(bad)
