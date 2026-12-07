"""Tests for the WebSocket commands and the HTTP views."""

from __future__ import annotations

import hashlib
from pathlib import Path

import aiohttp
from homeassistant.helpers import device_registry as dr, issue_registry as ir
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.device_passport.const import DOMAIN, ISSUE_TO_CLASSIFY


def _device(hass, name: str, ident: str) -> dr.DeviceEntry:
    entry = MockConfigEntry(domain="zha")
    entry.add_to_hass(hass)
    return dr.async_get(hass).async_get_or_create(
        config_entry_id=entry.entry_id,
        identifiers={("zha", ident)},
        name=name,
        manufacturer="NodOn",
        model="SIN-4-1-20",
    )


async def _add_invoice(entry, storage_path: Path, name: str, content: bytes) -> str:
    library = entry.runtime_data.library
    (library.inbox / name).write_bytes(content)
    await library.async_ingest_now([name])
    return hashlib.sha256(content).hexdigest()


async def test_passport_lifecycle(hass, loaded_entry, storage_path, hass_ws_client) -> None:
    """Save, link one invoice to two devices, unlink, discard, delete."""
    plug1 = _device(hass, "Prise salon", "a1")
    plug2 = _device(hass, "Prise bureau", "a2")
    sha = await _add_invoice(loaded_entry, storage_path, "facture.pdf", b"%PDF shared")
    client = await hass_ws_client(hass)

    await client.send_json_auto_id({"type": f"{DOMAIN}/data"})
    data = (await client.receive_json())["result"]
    names = [d["name"] for d in data["devices"]]
    assert names == ["Prise bureau", "Prise salon"]
    assert data["devices"][0]["suggested_communication"] == ["zigbee"]
    assert data["unclassified"] == [sha]

    await client.send_json_auto_id(
        {
            "type": f"{DOMAIN}/save",
            "device_id": plug1.id,
            "passport": {
                "shop": "Domadoo",
                "wiring": "neutral_required",
                "manufacturer_url": "https://nodon.fr",
            },
        }
    )
    result = await client.receive_json()
    assert result["success"]
    assert result["result"]["snapshot"]["manufacturer"] == "NodOn"

    await client.send_json_auto_id(
        {
            "type": f"{DOMAIN}/save",
            "device_id": plug1.id,
            "passport": {"manufacturer_url": "javascript:alert(1)"},
        }
    )
    result = await client.receive_json()
    assert not result["success"]
    assert result["error"]["code"] == "invalid_url"

    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/save", "device_id": "unknown", "passport": {}}
    )
    assert (await client.receive_json())["error"]["code"] == "device_not_found"

    for device in (plug1, plug2):
        await client.send_json_auto_id(
            {"type": f"{DOMAIN}/link", "device_id": device.id, "sha256": sha}
        )
        assert (await client.receive_json())["success"]
    assert ir.async_get(hass).async_get_issue(DOMAIN, ISSUE_TO_CLASSIFY) is None

    await client.send_json_auto_id({"type": f"{DOMAIN}/discard", "sha256": sha})
    assert (await client.receive_json())["error"]["code"] == "invoice_linked"

    for device in (plug1, plug2):
        await client.send_json_auto_id(
            {"type": f"{DOMAIN}/unlink", "device_id": device.id, "sha256": sha}
        )
        assert (await client.receive_json())["success"]
    assert ir.async_get(hass).async_get_issue(DOMAIN, ISSUE_TO_CLASSIFY) is not None

    await client.send_json_auto_id({"type": f"{DOMAIN}/discard", "sha256": sha})
    assert (await client.receive_json())["success"]
    assert ir.async_get(hass).async_get_issue(DOMAIN, ISSUE_TO_CLASSIFY) is None

    await client.send_json_auto_id({"type": f"{DOMAIN}/scan"})
    assert (await client.receive_json())["result"]["imported"] == []

    await client.send_json_auto_id({"type": f"{DOMAIN}/delete", "device_id": plug1.id})
    assert (await client.receive_json())["success"]
    assert plug1.id not in loaded_entry.runtime_data.store.passports


async def test_orphan_reattach(hass, loaded_entry, hass_ws_client) -> None:
    """A passport whose device disappeared can move to the new device."""
    old = _device(hass, "Ancien", "old")
    new = _device(hass, "Nouveau", "new")
    client = await hass_ws_client(hass)
    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/save", "device_id": old.id, "passport": {"shop": "Castorama"}}
    )
    assert (await client.receive_json())["success"]
    dr.async_get(hass).async_remove_device(old.id)

    await client.send_json_auto_id({"type": f"{DOMAIN}/data"})
    assert (await client.receive_json())["result"]["orphans"] == [old.id]

    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/reattach", "from_device_id": old.id, "to_device_id": new.id}
    )
    assert (await client.receive_json())["success"]
    assert loaded_entry.runtime_data.store.passports[new.id]["shop"] == "Castorama"

    await client.send_json_auto_id(
        {"type": f"{DOMAIN}/reattach", "from_device_id": old.id, "to_device_id": new.id}
    )
    assert (await client.receive_json())["error"]["code"] == "passport_not_found"


async def test_admin_only_and_not_loaded(
    hass, loaded_entry, hass_ws_client, hass_admin_user
) -> None:
    """Non-admins are refused; commands answer not_loaded after unload."""
    client = await hass_ws_client(hass)
    hass_admin_user.groups = []
    await client.send_json_auto_id({"type": f"{DOMAIN}/data"})
    assert (await client.receive_json())["error"]["code"] == "unauthorized"

    hass_admin_user.groups = [await hass.auth.async_get_group("system-admin")]
    await hass.config_entries.async_unload(loaded_entry.entry_id)
    await client.send_json_auto_id({"type": f"{DOMAIN}/data"})
    assert (await client.receive_json())["error"]["code"] == "not_loaded"


async def test_upload_and_download(hass, loaded_entry, hass_client) -> None:
    """Multiple upload through the pipeline, then open the invoice."""
    client = await hass_client()
    form = aiohttp.FormData()
    form.add_field("file", b"%PDF one", filename="../facture 1.pdf")
    form.add_field("file", b"%PDF one", filename="copie.pdf")
    form.add_field("file", b"hello", filename="notes.txt")
    response = await client.post("/api/device_passport/upload", data=form)
    assert response.status == 200
    result = await response.json()
    assert result["imported"] == ["facture 1.pdf"]
    assert result["duplicates"] == ["copie.pdf"]
    assert result["rejected"] == ["notes.txt"]

    sha = hashlib.sha256(b"%PDF one").hexdigest()
    response = await client.get(f"/api/device_passport/invoice/{sha}")
    assert response.status == 200
    assert await response.read() == b"%PDF one"
    assert response.headers["Content-Type"] == "application/pdf"
    assert "inline" in response.headers["Content-Disposition"]

    response = await client.get(f"/api/device_passport/invoice/{'0' * 64}")
    assert response.status == 404


async def test_http_admin_only(hass, loaded_entry, hass_client, hass_admin_user) -> None:
    """Upload and download are refused to non-admins."""
    hass_admin_user.groups = []
    client = await hass_client()
    response = await client.post("/api/device_passport/upload", data=aiohttp.FormData())
    assert response.status == 403
    response = await client.get(f"/api/device_passport/invoice/{'0' * 64}")
    assert response.status == 403
