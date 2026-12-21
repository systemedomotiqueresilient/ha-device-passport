# Device Passport

**An enhanced identity card for every device of Home Assistant.**
Purchase date, shop, warranty, manufacturer and shop links, wiring (neutral or not),
communication, local control… and the invoices, stored once and linked to as many
devices as needed.

[Français plus bas](#français)

> Version 0.1.1. A project of [SDR – Système Domotique Résilient](https://systemedomotiqueresilient.substack.com): local-first, no cloud, no third-party service.

## Features

- **One passport per Home Assistant device**: purchase date, shop or website (suggested from the shops you already used), price, end of warranty (with a "+2 years" shortcut and the days left), serial number.
- **Wiring**: *Neutral required*, *No neutral* or *With or without neutral*, shown as a clear badge, with the minimum load and "bypass required" for no-neutral modules.
- **Communication**: Zigbee, Z-Wave, Wi-Fi, Bluetooth, Thread, Matter over Wi-Fi or Thread, KNX, Ethernet… Suggested from the device's integration (ZHA, Zigbee2MQTT, Z-Wave JS, ESPHome…), always editable.
- **Local control**: local, cloud only, or after reflashing (ESPHome, Tasmota).
- **Links**: manufacturer page and several shop pages (label, price, date), clickable in the passport.
- **Shared invoices**: an invoice for several devices is stored **once** (SHA-256) and linked to each of them. A duplicate is detected and set aside.
- **Two ways to add invoices**, one single pipeline:
  - drop files in the `inbox` folder (Samba, NAS, network scanner): they are filed automatically once completely copied;
  - send several files at once from the panel.
- **Invoices to classify**: a repair stays open while some invoices are linked to no device.
- **Re-paired module**: a passport left orphan (device removed or paired again) can be moved to the new device, history included.
- **Internal filters**: what is not a device you bought is hidden automatically: network probes (Ping, Wake on LAN), software and services (backup locations, weather, helpers, Zigbee2MQTT bridge, SDR integrations…), virtual devices (QEMU disks, Proxmox). A device with a passport is never hidden. In a device's page you can always show or hide it, or hide every device of an integration; the *Show hidden devices* box lists them with the reason.
- Administrators only. Nothing leaves your network.

## Installation

<!-- ha-marketplace:exclude-start -->
[![Open your Home Assistant instance and open this repository.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=systemedomotiqueresilient&repository=ha-device-passport&category=integration)

### Marketplace (Home Assistant 2026.11 and newer)

1. *Settings → Marketplace*, search for **Device Passport**. Until it is listed in the default catalog: *Add from link* (top right) → `https://github.com/systemedomotiqueresilient/ha-device-passport` → *Add*.
2. *Install*, choose the version, *Install*.
3. The integration page opens: add **Device Passport** (otherwise *Settings → Devices & services → Add integration*).

### HACS (Home Assistant 2026.3 to 2026.10)

1. HACS → ⋮ → *Custom repositories* → `https://github.com/systemedomotiqueresilient/ha-device-passport`, category *Integration*.
2. Install **Device Passport**, then restart Home Assistant (*Settings → System → Restart*).
3. *Settings → Devices & services → Add integration → Device Passport*.

### Manual

Copy `custom_components/device_passport` into your `config/custom_components/` folder, restart, then add the integration.
<!-- ha-marketplace:exclude-end -->

Requires Home Assistant **2026.3** or newer.

## Configuration

| Option | Default | Description |
| --- | --- | --- |
| Folder for the invoice files | `/share/device_passport` (HA OS) | Where the files are kept. Must be an absolute, writable path. |
| Inbox scan interval | 5 min (1–60) | How often the `inbox` folder is checked. |
| Large file warning | 10 MB (1–200) | Above this size an invoice is accepted but flagged as large. |

All options can be changed later with the cog of the integration. Changing the folder does **not** move existing files: move the folder content yourself first.

### Where is the data, and what is in my backups?

- **Passports and the invoice index** (light) are in `.storage/device_passport.data`: always part of the Home Assistant backup.
- **Invoice files** are in the folder you chose. With `/share/device_passport`, you decide in *Settings → System → Backups* whether the `share` folder is included, or you mount it on a NAS with *Settings → System → Storage → Network storage* (usage *Share*). A badly configured scanner will not bloat your backups.

Folder layout:

```
device_passport/
├── inbox/              ← drop your invoices here
│   ├── _duplicates/    ← same content as an invoice already filed
│   └── _rejected/      ← unsupported files, and invoices you set aside
└── invoices/2026/      ← filed invoices, one copy each
```

Accepted formats: PDF, JPG, PNG. Nothing is ever deleted by the integration.

## Usage

Open **Device Passport** in the sidebar.

- **Devices** tab: search, filter (with or without passport, orphans), open a device, *Edit*, *Save*.
- **Invoices** tab: add files, scan the inbox now, link each invoice *To classify* to one or several devices, or set it aside.

## Removal

*Settings → Devices & services → Device Passport → ⋮ → Delete*. With the Marketplace, *Delete and uninstall* does both in one step; with HACS, remove it in HACS afterwards.
Your passports (`.storage/device_passport.data`) and invoice files are **kept**: adding the integration again finds them back. Delete them by hand if you want them gone.

## Privacy

No internet access, no account, no telemetry. Diagnostics contain counts only (no shop, price, link or file name).

## Contributing

Issues are welcome. Pull requests only after the maintainer's explicit approval in an issue: see [CONTRIBUTING.md](CONTRIBUTING.md).

---

## Français

**Une carte d'identité améliorée pour chaque appareil de Home Assistant.**
Date d'achat, magasin, garantie, liens fabricant et marchands, câblage (avec ou sans neutre),
communication, contrôle local… et les factures, stockées une seule fois et rattachées à autant
d'appareils que nécessaire.

### Fonctions

- **Une fiche par appareil HA** : date d'achat, magasin ou site (suggestions d'après vos magasins déjà saisis), prix, fin de garantie (raccourci « +2 ans » et jours restants), numéro de série.
- **Câblage** : *Neutre obligatoire*, *Sans neutre* ou *Avec ou sans neutre*, en badge bien visible, avec la charge minimale et « bypass requis » pour le sans-neutre.
- **Communication** : Zigbee, Z-Wave, Wi-Fi, Bluetooth, Thread, Matter over Wi-Fi ou Thread, KNX, Ethernet… suggérée d'après l'intégration de l'appareil, toujours modifiable.
- **Contrôle local** : local, cloud seulement, ou après reflashage (ESPHome, Tasmota).
- **Liens** : page du fabricant et plusieurs pages marchandes (libellé, prix, date), cliquables dans la fiche.
- **Factures partagées** : une facture commune à plusieurs appareils est stockée **une seule fois** (SHA-256) et rattachée à chacun. Un doublon est détecté et écarté.
- **Deux façons d'ajouter des factures**, un seul circuit :
  - dépôt dans le dossier `inbox` (Samba, NAS, scanner réseau) : classement automatique une fois le fichier entièrement copié ;
  - envoi de plusieurs fichiers d'un coup depuis le panneau.
- **Factures à classer** : une réparation reste ouverte tant qu'une facture n'est rattachée à aucun appareil.
- **Module réappairé** : une fiche orpheline peut être déplacée vers le nouvel appareil, avec son historique.
- **Filtres internes** : ce qui n'est pas un appareil acheté est masqué automatiquement : sondes réseau (Ping, Wake on LAN), logiciels et services (emplacements de sauvegarde, météo, entrées d'aide, pont Zigbee2MQTT, intégrations SDR…), appareils virtuels (disques QEMU, Proxmox). Un appareil qui a une fiche n'est jamais masqué. Dans la page d'un appareil, vous pouvez toujours l'afficher ou le masquer, ou masquer tous les appareils d'une intégration ; la case *Afficher les appareils masqués* les liste avec la raison.
- Réservé aux administrateurs. Rien ne sort de votre réseau.

### Installation

<!-- ha-marketplace:exclude-start -->
**Marketplace (Home Assistant 2026.11 et plus)** : *Paramètres → Marketplace*, rechercher **Device Passport**. Tant qu'elle n'est pas au catalogue : *Ajouter grâce à un lien* (en haut à droite) → `https://github.com/systemedomotiqueresilient/ha-device-passport` → *Ajouter*, puis *Installer*. La page d'ajout de l'intégration s'ouvre ensuite.

**HACS (Home Assistant 2026.3 à 2026.10)** : HACS → ⋮ → *Dépôts personnalisés* → `https://github.com/systemedomotiqueresilient/ha-device-passport`, catégorie *Intégration* ; installer **Device Passport**, redémarrer (*Paramètres → Système → Redémarrer*), puis *Paramètres → Appareils et services → Ajouter une intégration → Device Passport*.
<!-- ha-marketplace:exclude-end -->

Home Assistant **2026.3** ou plus récent.

### Sauvegardes

Les fiches (légères) sont toujours dans la sauvegarde de Home Assistant. Les fichiers des factures restent dans le dossier choisi : avec `/share/device_passport`, vous décidez d'inclure ou non le dossier `share` dans vos sauvegardes, ou vous le montez sur un NAS (*Paramètres → Système → Stockage → Stockage réseau*, usage *Partage*).

### Suppression

Les fiches et les fichiers sont **conservés** à la suppression de l'intégration : la réinstaller les retrouve.

### Contribuer

Les issues sont bienvenues. Les pull requests seulement après l'accord explicite du mainteneur dans une issue : voir [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
