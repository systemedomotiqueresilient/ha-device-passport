"""Tests for the passport store and its validation."""

from __future__ import annotations

import pytest

from custom_components.device_passport.store import (
    PassportError,
    PassportStore,
    clean_date,
    clean_number,
    clean_passport,
    clean_url,
)

SHA_A = "a" * 64
SHA_B = "b" * 64


def test_clean_helpers() -> None:
    """Dates, URLs and numbers are checked."""
    assert clean_date("2026-12-07") == "2026-12-07"
    assert clean_date("") == ""
    with pytest.raises(PassportError):
        clean_date("07/12/2026")
    assert clean_url("https://example.org/p") == "https://example.org/p"
    for bad in ("javascript:alert(1)", "ftp://x.org", "example.org"):
        with pytest.raises(PassportError):
            clean_url(bad)
    assert clean_number("12,5") == 12.5
    assert clean_number("") is None
    with pytest.raises(PassportError):
        clean_number("-1")
    with pytest.raises(PassportError):
        clean_number("abc")


def test_clean_passport() -> None:
    """Empty links are dropped, communication is de-duplicated, choices are checked."""
    cleaned = clean_passport(
        {
            "shop": "  Domadoo  ",
            "merchant_links": [
                {"label": "A", "url": "https://shop.example/a", "price": "29.90"},
                {"label": "empty", "url": ""},
            ],
            "communication": ["zigbee", "zigbee", "wifi"],
            "wiring": "no_neutral",
            "bypass_required": 1,
        }
    )
    assert cleaned["shop"] == "Domadoo"
    assert cleaned["merchant_links"] == [
        {"variant": "", "label": "A", "url": "https://shop.example/a", "price": 29.9, "date": ""}
    ]
    assert cleaned["communication"] == ["zigbee", "wifi"]
    assert cleaned["bypass_required"] is True
    with pytest.raises(PassportError):
        clean_passport({"wiring": "maybe"})
    with pytest.raises(PassportError):
        clean_passport({"communication": ["smoke_signals"]})


async def test_links_and_unclassified(hass) -> None:
    """One invoice, several devices; unclassified tracks unlinked invoices."""
    store = PassportStore(hass)
    await store.async_load()
    store.add_invoice({"sha256": SHA_A, "filename": "a.pdf", "path": "invoices/a.pdf"})
    store.add_invoice({"sha256": SHA_B, "filename": "b.pdf", "path": "invoices/b.pdf"})
    assert sorted(store.unclassified()) == [SHA_A, SHA_B]

    store.link_invoice("dev1", SHA_A, {"name": "Plug 1"})
    store.link_invoice("dev2", SHA_A, {"name": "Plug 2"})
    store.link_invoice("dev2", SHA_A, {"name": "Plug 2"})
    assert store.invoice_links(SHA_A) == ["dev1", "dev2"]
    assert store.passports["dev2"]["invoices"] == [SHA_A]
    assert store.unclassified() == [SHA_B]

    with pytest.raises(PassportError):
        store.link_invoice("dev1", "c" * 64, {})

    store.unlink_invoice("dev1", SHA_A)
    store.delete_passport("dev2")
    assert sorted(store.unclassified()) == [SHA_A, SHA_B]

    store.link_invoice("dev1", SHA_B, {})
    store.remove_invoice(SHA_B)
    assert store.passports["dev1"]["invoices"] == []


async def test_save_and_reattach(hass) -> None:
    """A passport keeps its data when moved to a re-paired device."""
    store = PassportStore(hass)
    await store.async_load()
    store.save_passport("old", {"shop": "Leroy Merlin"}, {"name": "Switch"})
    store.save_passport("other", {}, {"name": "Other"})

    with pytest.raises(PassportError):
        store.reattach("old", "other", {})
    with pytest.raises(PassportError):
        store.reattach("missing", "new", {})

    store.reattach("old", "new", {"name": "Switch (new)"})
    assert "old" not in store.passports
    assert store.passports["new"]["shop"] == "Leroy Merlin"
    assert store.passports["new"]["snapshot"]["name"] == "Switch (new)"

    await store.async_save_now()
    reloaded = PassportStore(hass)
    await reloaded.async_load()
    assert reloaded.passports["new"]["shop"] == "Leroy Merlin"
