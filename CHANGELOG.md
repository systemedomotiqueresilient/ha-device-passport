# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-30

### Added

- Passports for hardware Home Assistant does not know (PoE injector, power supply, unmanaged switch…), with name, manufacturer and model entered by hand, the same fields as any passport, and their own invoices.
- Accessories: such a passport can be attached to a Home Assistant device, one level only. The device lists its accessories and offers "Add an accessory"; moving an orphan passport to a re-paired device takes its accessories along.
- Product type (bridge, bulb, plug, switch, button, shutter module, sensor, heating, camera, media, network, power supply, other with free text), suggested from the device's entities.
- Currency of the price, Home Assistant's by default; amounts formatted in the user's language.
- Several manufacturer pages and a variant (colour, size…) on every manufacturer and shop page; shop pages shown as a table with a header row and "-" in empty cells.
- Time of the next automatic scan, shown when files are still waiting.
- Test guard: a test fails if the integration touches the disk from the event loop.
- French README (README.fr.md), shared SDR templates for README, ROADMAP and workflows; release workflow attaching `device_passport.zip`.

### Changed

- "Scan the inbox now" reads the folder twice, a few seconds apart: complete files are filed and duplicates set aside at once, instead of waiting for the next scan.
- Dates and times follow the user's Home Assistant profile (language, date format, time format, time zone server or local).
- Integrations are shown by their name ("Shelly") instead of their domain ("shelly").
- A shop written as a web address (for example `shop.example`) is shown as a link.
- Passports saved with 0.1.x are converted when loaded: the manufacturer page becomes the first of the manufacturer pages.

## [0.1.1] - 2026-12-18

### Fixed

- Opening an invoice no longer touches the disk on the event loop: resolving the stored path and checking that the file exists now run in the executor, so a slow or stale network mount behind `/share` cannot stall Home Assistant (catalog review).
- The config flow checks whether `/share` exists in the executor instead of on the event loop.

## [0.1.0] - 2026-12-13

### Added

- One passport per Home Assistant device: purchase date, shop, price, end of warranty, serial number, notes.
- Wiring (neutral required / no neutral / both), minimum load, bypass required.
- Communication (multiple values, suggested from the device's integration) and local control.
- Manufacturer link and several shop links, clickable.
- Invoices stored once (SHA-256) and linked to several devices; duplicates set aside.
- Inbox folder scanned periodically (file taken once stable) and multiple upload from the panel, through the same pipeline.
- Repair while invoices are linked to no device.
- Orphan passports can be moved to a re-paired device.
- Internal filters: network probes (Ping, Wake on LAN…), software and services (backup locations, weather, helpers, SDR integrations…) and virtual devices (QEMU, Proxmox VMs and containers) are hidden automatically, also using the integration type declared in each manifest (service, system, helper; MQTT excepted); Proxmox nodes (physical hosts) stay visible; a device with a passport is never hidden; per-device and per-integration choices; "Show hidden devices" toggle.
- Sidebar panel (administrators), FR/EN.
- Diagnostics (counts only), brand icon, manifest category.
- Quality scale (54 rules, silver) checked by ha-sdr's iqs_check.py 1.1.0; manifest checked by check_manifest.py; coverage ≥ 95 %.
- README: Marketplace (HA 2026.11+) and HACS installation, hidden in the Marketplace view.

[Unreleased]: https://github.com/systemedomotiqueresilient/ha-device-passport/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/systemedomotiqueresilient/ha-device-passport/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/systemedomotiqueresilient/ha-device-passport/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/systemedomotiqueresilient/ha-device-passport/releases/tag/v0.1.0
