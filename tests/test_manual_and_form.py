"""Tests for 0.2.0: manual passports, accessories, new passport fields, manual scan."""

from __future__ import annotations

import hashlib

from homeassistant.helpers import device_registry as dr, entity_registry as er
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.device_passport.const import DOMAIN
from custom_components.device_passport.devices import suggest_product_type
from custom_components.device_passport.store import (
    PassportError,
    PassportStore,
    clean_passport,
    normalize_passport,
)


def test_product_type_suggestion() -> None:
    """The product type is guessed from the entities, a hub from its children."""
    assert suggest_product_type({"light", "sensor"}, False) == "bulb"
    assert suggest_product_type({"switch", "sensor"}, False) == "plug"
    assert suggest_product_type({"cover"}, False) == "shutter"
    assert suggest_product_type({"climate", "sensor"}, False) == "heating"
    assert suggest_product_type({"event", "sensor"}, False) == "button"
    assert suggest_product_type({"sensor", "binary_sensor"}, False) == "sensor"
    assert suggest_product_type({"light"}, True) == "bridge"
    assert suggest_product_type(set(), False) == ""
    assert suggest_product_type({"update"}, False) == ""


def test_new_fields_are_cleaned() -> None:
    """Product type, currency, links by variant."""
    cleaned = clean_passport(
        {
            "product_type": "other",
            "product_type_text": "Injecteur PoE",
            "currency": "usd",
            "manufacturer_links": [
                {"variant": "Blanc", "url": "https://maker.example/white"},
                {"variant": "Noir", "url": "https://maker.example/black"},
                {"variant": "", "url": ""},
            ],
            "merchant_links": [
                {"variant": "Noir", "label": "Shop", "url": "https://s.example", "price": "9,90"}
            ],
        }
    )
    assert cleaned["product_type_text"] == "Injecteur PoE"
    assert cleaned["currency"] == "USD"
    assert [link["variant"] for link in cleaned["manufacturer_links"]] == ["Blanc", "Noir"]
    assert cleaned["merchant_links"][0]["variant"] == "Noir"
    assert cleaned["merchant_links"][0]["price"] == 9.9
    # The free text only counts for "other"
    assert (
        clean_passport({"product_type": "plug", "product_type_text": "x"})["product_type_text"]
        == ""
    )
    for bad in ({"currency": "EURO"}, {"currency": "€"}, {"product_type": "toaster"}):
        with pytest.raises(PassportError):
            clean_passport(bad)


def test_old_passports_are_migrated() -> None:
    """A 0.1.x passport gets the new fields; its manufacturer page becomes a list."""
    old = {
        "shop": "Domadoo",
        "manufacturer_url": "https://nodon.fr",
        "merchant_links": [{"label": "A", "url": "https://a.example", "price": 1.0, "date": ""}],
        "invoices": ["x"],
    }
    new = normalize_passport(old)
    assert new["manufacturer_links"] == [{"variant": "", "url": "https://nodon.fr"}]
    assert "manufacturer_url" not in new
    assert new["merchant_links"][0]["variant"] == ""
    assert new["product_type"] == ""
    assert new["currency"] == ""
    assert new["invoices"] == ["x"]
    assert normalize_passport(new) == new


async def test_manual_passports_in_the_store(hass) -> None:
    """Create, update, accessories, orphans and reattach with accessories."""
    store = PassportStore(hass)
    await store.async_load()
    with pytest.raises(PassportError):
        store.create_manual({"name": "  "})
    injector = store.create_manual(
        {"name": "Injecteur PoE", "model": "TL-PoE150S", "parent": "dev1"}
    )
    standalone = store.create_manual({"name": "Switch non administrable"})
    assert injector.startswith("manual_")
    assert store.accessories("dev1") == [injector]
    assert store.passports[injector]["snapshot"]["name"] == "Injecteur PoE"
    store.save_manual(injector, {"name": "Injecteur PoE 30 W", "parent": "dev1"})
    assert store.passports[injector]["snapshot"]["name"] == "Injecteur PoE 30 W"
    with pytest.raises(PassportError):
        store.save_manual("dev1", {"name": "x"})

    store.save_passport("dev1", {"shop": "Domadoo"}, {"name": "SLZB-06"})
    assert store.orphans({"dev2"}) == ["dev1"]  # manual passports are never orphans
    store.reattach("dev1", "dev2", {"name": "SLZB-06"})
    assert store.accessories("dev2") == [injector]
    assert store.passports[standalone]["parent"] == ""
    with pytest.raises(PassportError):
        store.reattach(injector, "dev3", {})


def _device(hass, name: str, ident: str, domain: str = "zha") -> dr.DeviceEntry:
    entry = MockConfigEntry(domain=domain)
    entry.add_to_hass(hass)
    return dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={(domain, ident)},
        name=name,
        manufacturer="SMLight",
        model="SLZB-06",
    )


async def test_manual_passport_api(hass, loaded_entry, hass_ws_client) -> None:
    """Create an accessory, edit it, link an invoice to it, refuse an unknown parent."""
    dongle = _device(hass, "SLZB-06", "s1")
    er.async_get(hass).async_get_or_create(
        "light", "zha", "s1-light", device_id=dongle.id, config_entry=None
    )
    library = loaded_entry.runtime_data.library
    (library.inbox / "poe.pdf").write_bytes(b"%PDF poe")
    await library.async_ingest_now(["poe.pdf"])
    sha = hashlib.sha256(b"%PDF poe").hexdigest()
    client = await hass_ws_client(hass)

    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/manual_create", "passport": {"name": "x", "parent": "nope"}}
    )
    assert (await client.receive_json())["error"]["code"] == "parent_not_found"
    await client.send_json_auto_id({"type": f"{DOMAIN}/manual_create", "passport": {"name": ""}})
    assert (await client.receive_json())["error"]["code"] == "name_required"

    await client.send_json_auto_id(
        {
            "type": f"{DOMAIN}/manual_create",
            "passport": {"name": "Injecteur PoE", "parent": dongle.id, "product_type": "network"},
        }
    )
    manual_id = (await client.receive_json())["result"]["id"]

    await client.send_json_auto_id(
        {
            "type": f"{DOMAIN}/save",
            "device_id": manual_id,
            "passport": {"name": "Injecteur PoE", "parent": dongle.id, "price": "12.5"},
        }
    )
    assert (await client.receive_json())["result"]["price"] == 12.5
    await client.send_json_auto_id(
        {
            "type": f"{DOMAIN}/save",
            "device_id": manual_id,
            "passport": {"name": "Injecteur PoE", "parent": "gone"},
        }
    )
    assert (await client.receive_json())["error"]["code"] == "parent_not_found"

    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/link", "device_id": manual_id, "sha256": sha}
    )
    assert (await client.receive_json())["success"]
    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/link", "device_id": "manual_unknown", "sha256": sha}
    )
    assert (await client.receive_json())["error"]["code"] == "passport_not_found"

    await client.send_json_auto_id({"type": f"{DOMAIN}/data"})
    data = (await client.receive_json())["result"]
    assert data["passports"][manual_id]["invoices"] == [sha]
    assert data["orphans"] == []
    assert data["unclassified"] == []
    assert data["settings"]["currency"] == hass.config.currency
    assert "next_scan_at" in data
    device = next(d for d in data["devices"] if d["id"] == dongle.id)
    assert device["integration_names"]["zha"]
    assert device["suggested_product_type"] == "bulb"


async def test_manual_scan_takes_complete_files_at_once(hass, loaded_entry) -> None:
    """The scan asked by the user reads twice and takes a complete file at once."""
    library = loaded_entry.runtime_data.library
    library.store.add_invoice(
        {
            "sha256": hashlib.sha256(b"%PDF dup").hexdigest(),
            "filename": "a.pdf",
            "path": "invoices/a.pdf",
            "size": 8,
            "large": False,
            "mime": "application/pdf",
            "added_at": "2026-12-01T00:00:00+00:00",
        }
    )
    (library.inbox / "new.pdf").write_bytes(b"%PDF new")
    (library.inbox / "copy.pdf").write_bytes(b"%PDF dup")
    report = await library.async_scan_now(pause=0)
    assert report.imported == ["new.pdf"]
    assert report.duplicates == ["copy.pdf"]
    assert report.waiting == 0
    assert library.last_report is report
    # Nothing waiting: a single reading is enough
    assert (await library.async_scan_now(pause=0)).imported == []
