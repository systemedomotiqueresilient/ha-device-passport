# Device Passport

🇬🇧 **English** · 🇫🇷 [Français](README.fr.md)

<!-- ha-marketplace:exclude-start -->
[![Validate](https://github.com/systemedomotiqueresilient/ha-device-passport/actions/workflows/validate.yml/badge.svg)](https://github.com/systemedomotiqueresilient/ha-device-passport/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/systemedomotiqueresilient/ha-device-passport)](https://github.com/systemedomotiqueresilient/ha-device-passport/releases)
<!-- ha-marketplace:exclude-end -->

**An enhanced identity card for every device of Home Assistant, and for the hardware it does not know.**

Device Passport keeps what Home Assistant does not: where and when a device was bought, its warranty, how it is wired, how it communicates, its manufacturer and shop pages, and its invoices, stored once and linked to as many devices as needed. It is for anyone who has ever looked for an invoice the day a module failed. It never goes on the internet, never changes your devices and never writes your configuration files.

- One passport per Home Assistant device, plus passports for hardware Home Assistant cannot see (PoE injector, power supply…), attached to their device.
- Invoices stored once (SHA-256), dropped in a folder or sent from the panel, linked to several devices.
- Automatic filters that hide what you never bought (network probes, services, virtual devices).

**Status:** In the Home Assistant Marketplace catalog.

📖 **Integration page** (in French): <https://www.systemedomotiqueresilient.fr/integrations/device-passport/>

<!-- ha-marketplace:exclude-start -->
## Installation

### Marketplace (Home Assistant 2026.11+)

*Settings → Marketplace* → search for **Device Passport** → Install.

### HACS (Home Assistant before 2026.11)

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=systemedomotiqueresilient&repository=ha-device-passport&category=integration)

### Manual

Copy `custom_components/device_passport/` into `/config/custom_components/` and restart Home Assistant.
<!-- ha-marketplace:exclude-end -->

Requires Home Assistant **2026.3** or newer.

## Configuration

*Settings → Devices & services → Add integration → Device Passport*.

- Folder for the invoice files: where the files are kept; an absolute, writable path (default: `/share/device_passport` on Home Assistant OS).
- Inbox scan interval: how often the `inbox` folder is checked (default: 5 minutes, 1 to 60).
- Large file warning: above this size an invoice is accepted but flagged as large (default: 10 MB, 1 to 200).

All options can be changed later with the cog of the integration. Changing the folder does **not** move the existing files: move the folder content yourself first.

## Usage

Open **Device Passport** in the sidebar (administrators only).

### Devices

Search, filter (with or without a passport, outside Home Assistant, orphans), open a device, *Edit*, *Save*. A passport holds:

- **Product type** (bridge, bulb, plug, switch, button, shutter module, sensor, heating…), suggested from the device's entities.
- **Purchase**: date, shop or website (an address such as `shop.example` becomes a link), price with its currency (Home Assistant's by default), end of warranty with a "+2 years" shortcut and the days left, serial number.
- **Wiring**: *Neutral required*, *No neutral* or *With or without neutral*, minimum load, bypass required.
- **Communication** (Zigbee, Z-Wave, Wi-Fi, Bluetooth, Thread, Matter, KNX, Ethernet…), suggested from the device's integration, and **local control**.
- **Links**: several manufacturer pages and several shop pages, each with a variant (colour, size…); the shop pages are shown as a table.
- **Invoices** and notes.

Dates and times follow your Home Assistant profile (language, date format, time zone).

### Hardware outside Home Assistant

*Hardware outside Home Assistant* creates a passport for a device Home Assistant does not know, such as the PoE injector of a Zigbee coordinator. It can be attached to a Home Assistant device: the device lists it under **Accessories**, and *Add an accessory* creates one directly from the device's page. One level only: an accessory has no accessories of its own. Consumables such as cables need no passport; their invoice can go on the device's passport.

### Invoices

- Drop files in the `inbox` folder (Samba, NAS, network scanner): they are filed automatically once completely copied.
- Or send several files at once from the panel.
- *Scan the inbox now* reads the folder twice, a few seconds apart: files already complete are filed at once, a duplicate is set aside at once, and files still being copied wait for the next automatic scan, whose time is shown.
- Link each invoice *To classify* to one or several devices or accessories, or set it aside. A repair stays open while some invoices are linked to nothing.

### Re-paired module

A passport left orphan (device removed or paired again) can be moved to the new device, with its history and its accessories.

### Internal filters

What is not a device you bought is hidden automatically: network probes (Ping, Wake on LAN), software and services (backup locations, weather, helpers, Zigbee2MQTT bridge, SDR integrations…), virtual devices. A device with a passport is never hidden. In a device's page you can show or hide it, or hide every device of an integration; *Show hidden devices* lists them with the reason.

## Data and backups

- **Passports and the invoice index** (light) are in `.storage/device_passport.data`: always part of the Home Assistant backup.
- **Invoice files** are in the folder you chose. With `/share/device_passport`, you decide in *Settings → System → Backups* whether the `share` folder is included, or you mount it on a NAS (*Settings → System → Storage → Network storage*, usage *Share*). A badly configured scanner will not bloat your backups.

```
device_passport/
├── inbox/              ← drop your invoices here
│   ├── _duplicates/    ← same content as an invoice already filed
│   └── _rejected/      ← unsupported files, and invoices you set aside
└── invoices/2026/      ← filed invoices, one copy each
```

Accepted formats: PDF, JPG, PNG. Nothing is ever deleted by the integration.

## Privacy

No internet access, no account, no telemetry. Diagnostics contain counts only (no shop, price, link or file name).

## Removal

1. *Settings → Devices & services → Device Passport → ⋮ → Delete*.
2. Uninstall it: *Settings → Marketplace → Device Passport → ⋮ → Uninstall* (or HACS before 2026.11).
3. Your passports (`.storage/device_passport.data`) and invoice files are **kept**: adding the integration again finds them back. Delete them by hand if you want them gone.

## Development

```bash
pip install -r requirements_test.txt
pytest --cov
ruff check custom_components/ tests/
python tools/iqs_check.py custom_components/device_passport
```

A test guard fails any test in which the integration touches the disk from the event loop.

## Contributing

Issues are welcome. Pull requests only after the maintainer's explicit approval in an issue: see [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT — see [LICENSE](LICENSE).
