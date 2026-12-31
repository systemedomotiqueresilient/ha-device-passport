# Device Passport

🇬🇧 [English](README.md) · 🇫🇷 **Français**

<!-- ha-marketplace:exclude-start -->
[![Validate](https://github.com/systemedomotiqueresilient/ha-device-passport/actions/workflows/validate.yml/badge.svg)](https://github.com/systemedomotiqueresilient/ha-device-passport/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/systemedomotiqueresilient/ha-device-passport)](https://github.com/systemedomotiqueresilient/ha-device-passport/releases)
<!-- ha-marketplace:exclude-end -->

*Une carte d'identité pour chaque appareil de Home Assistant : achat, garantie, câblage, communication, liens et factures partagées.*

**Une carte d'identité améliorée pour chaque appareil de Home Assistant, et pour le matériel qu'il ne connaît pas.**

Device Passport garde ce que Home Assistant ne garde pas : où et quand un appareil a été acheté, sa garantie, son câblage, sa communication, ses pages fabricant et marchandes, et ses factures, stockées une seule fois et rattachées à autant d'appareils que nécessaire. Il s'adresse à tous ceux qui ont déjà cherché une facture le jour où un module tombe en panne. Il ne va jamais sur Internet, ne modifie jamais vos appareils et n'écrit jamais vos fichiers de configuration.

- Une fiche par appareil de Home Assistant, et des fiches pour le matériel qu'il ne voit pas (injecteur PoE, alimentation…), rattachées à leur appareil.
- Des factures stockées une seule fois (SHA-256), déposées dans un dossier ou envoyées depuis le panneau, rattachées à plusieurs appareils.
- Des filtres automatiques qui masquent ce que vous n'avez jamais acheté (sondes réseau, services, appareils virtuels).
- Des envies pour les achats futurs, et ce qui fonctionne encore sans Internet, sans Home Assistant ou sans réseau local.

**Statut :** Au catalogue du Marketplace de Home Assistant.

📖 **Fiche de l'intégration** : <https://www.systemedomotiqueresilient.fr/integrations/device-passport/>

<!-- ha-marketplace:exclude-start -->
## Installation

### Marketplace (Home Assistant 2026.11 et plus)

*Paramètres → Marketplace* → rechercher **Device Passport** → Installer.

### HACS (Home Assistant avant 2026.11)

[![Ouvrir dans HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=systemedomotiqueresilient&repository=ha-device-passport&category=integration)

### Manuelle

Copier `custom_components/device_passport/` dans `/config/custom_components/`, puis redémarrer Home Assistant.
<!-- ha-marketplace:exclude-end -->

Home Assistant **2026.3** ou plus récent.

## Configuration

*Paramètres → Appareils et services → Ajouter une intégration → Device Passport*.

- Dossier des factures : où les fichiers sont gardés ; un chemin absolu, accessible en écriture (par défaut : `/share/device_passport` sur Home Assistant OS).
- Intervalle de scan du dossier de dépôt : fréquence de vérification du dossier `inbox` (par défaut : 5 minutes, de 1 à 60).
- Seuil de fichier lourd : au-delà, une facture est acceptée mais signalée comme lourde (par défaut : 10 Mo, de 1 à 200).

Toutes les options se changent ensuite avec la roue crantée de l'intégration. Changer de dossier ne déplace **pas** les fichiers existants : déplacez d'abord le contenu du dossier vous-même.

## Utilisation

Ouvrir **Device Passport** dans la barre latérale (administrateurs seulement).

### Appareils

Chercher, filtrer (avec ou sans fiche, hors Home Assistant, Home Assistant seul canal, résilience à vérifier, orphelines), ouvrir un appareil, *Modifier*, *Enregistrer*. Une fiche contient :

- **Type de produit** (pont, ampoule, prise, interrupteur, bouton, module volet, capteur, chauffage…), suggéré d'après les entités de l'appareil, dans la carte Identité.
- **Achat** : date, magasin ou site (une adresse comme `boutique.example` devient un lien), prix avec sa monnaie (celle de Home Assistant par défaut), fin de garantie avec un raccourci « +2 ans » et les jours restants, numéro de série (une fois le produit possédé).
- **Câblage** : *Neutre obligatoire*, *Sans neutre* ou *Avec ou sans neutre*, charge minimale, bypass requis.
- **Communication** (Zigbee, Z-Wave, Wi-Fi, Bluetooth, Thread, Matter, KNX, Ethernet…), suggérée d'après l'intégration de l'appareil.
- **Résilience** (voir plus bas).
- **Liens** : plusieurs pages du fabricant et plusieurs pages marchandes, chacune avec une variante (couleur, taille…) ; les pages marchandes s'affichent en tableau.
- **Factures** et notes.

Les dates et les heures suivent votre profil Home Assistant (langue, format de date, fuseau horaire).

### Matériel hors Home Assistant

*Matériel hors Home Assistant* crée une fiche pour un appareil que Home Assistant ne connaît pas, comme l'injecteur PoE d'un coordinateur Zigbee. Elle peut être rattachée à un appareil de Home Assistant : celui-ci la liste dans ses **Accessoires**, et *Ajouter un accessoire* en crée une directement depuis la page de l'appareil. Un seul niveau : un accessoire n'a pas d'accessoires. Les consommables comme les câbles n'ont pas besoin de fiche ; leur facture peut aller sur la fiche de l'appareil.

### Envies

L'onglet **Envies** garde les produits que vous pensez acheter : pages du fabricant et pages marchandes avec leurs variantes et leurs prix, notes, compatibilité annoncée par la fiche produit (Maison d'Apple, Google Home, Alexa, SmartThings : en natif, par Matter ou par un pont), et les appareils que le produit remplacerait (l'appareil remplacé affiche alors « Remplacement prévu »). Une envie est *Envie*, *Possédé* ou *Abandonnée* :

- *Je l'ai acheté* fait passer l'envie en matériel possédé ; quand une facture est rattachée à une envie, la fiche le propose.
- Quand le produit apparaît dans Home Assistant, sa fiche est déplacée vers l'appareil (achat, liens, notes, factures). Un appareil de même fabricant et de même modèle est proposé automatiquement ; tout autre appareil peut être choisi.

### Résilience

Pour chaque appareil, la carte **Résilience** note ce qui fonctionne encore quand quelque chose tombe en panne. Device Passport ne garde que ce que vous saisissez : il ne surveille pas Internet, n'interroge jamais les appareils et n'est pas un dispositif d'alarme.

- **Écosystèmes** : Maison d'Apple (HomeKit), Matter (Apple ou Google), Google Home, Alexa, SmartThings, autre ; *Cet appareil seul*, ou *Cet appareil et ceux qui passent par lui* pour un pont (Hue, Aqara…) : ses appareils reçoivent l'écosystème sans avoir à le cocher sur chacun, sauf si un appareil est marqué comme non exposé par son pont. Une date de dernière vérification peut être notée.
- **Sans Internet** : fonctionne, dégradé, perdu ou inconnu ; suggéré d'après l'`iot_class` de l'intégration, toujours modifiable. *Contrôle local possible après reflashage* peut être coché.
- **Si Home Assistant tombe** et **si le réseau local tombe** : les accès qui restent (Maison d'Apple, Google Home, assistant vocal, app du fabricant en local, commande physique ou liaison Zigbee directe, télécommande appairée au même pont…), ou *plus rien*. Laissé vide, l'appareil compte comme *à vérifier*, jamais comme un point faible.

Les filtres *Home Assistant seul canal* et *Résilience à vérifier* listent les points faibles et ce qui reste à renseigner. La carte Résilience concerne les appareils installés ; une envie dont la fiche produit n'annonce aucun écosystème compatible affiche un avertissement.

#### Action `device_passport.get_resilience`

Renvoie les appareils qui ont une fiche et leur état pour une panne (`internet`, `ha` ou `lan`), éventuellement pour une pièce ou un écosystème : `works`, `degraded`, `lost`, `unknown` ou `to_check`, avec les accès qui restent et les écosystèmes.

```yaml
action: device_passport.get_resilience
data:
  outage: internet
  area: cuisine
response_variable: resilience
```

Une automatisation peut par exemple l'appeler quand deux cibles Ping sur Internet sont injoignables depuis trois minutes, puis envoyer une notification locale avec les appareils qui fonctionnent encore. Device Passport ne l'envoie pas lui-même.

### Factures

- Déposer des fichiers dans le dossier `inbox` (Samba, NAS, scanner réseau) : ils sont classés automatiquement une fois entièrement copiés.
- Ou envoyer plusieurs fichiers d'un coup depuis le panneau.
- *Scanner le dossier de dépôt* lit le dossier deux fois, à quelques secondes d'intervalle : les fichiers déjà complets sont classés tout de suite, un doublon est écarté tout de suite, et les fichiers encore en cours de copie attendent le prochain scan automatique, dont l'heure est affichée.
- Rattacher chaque facture *À classer* à un ou plusieurs appareils ou accessoires, ou l'écarter. Une réparation reste ouverte tant qu'une facture n'est rattachée à rien.

### Module réappairé

Une fiche orpheline (appareil supprimé ou réappairé) peut être déplacée vers le nouvel appareil, avec son historique et ses accessoires.

### Filtres internes

Ce qui n'est pas un appareil acheté est masqué automatiquement : sondes réseau (Ping, Wake on LAN), logiciels et services (emplacements de sauvegarde, météo, entrées d'aide, pont Zigbee2MQTT, intégrations SDR…), appareils virtuels. Un appareil qui a une fiche n'est jamais masqué. Dans la page d'un appareil, vous pouvez l'afficher ou le masquer, ou masquer tous les appareils d'une intégration ; *Afficher les appareils masqués* les liste avec la raison.

## Données et sauvegardes

- **Les fiches et l'index des factures** (légers) sont dans `.storage/device_passport.data` : toujours dans la sauvegarde de Home Assistant.
- **Les fichiers des factures** sont dans le dossier choisi. Avec `/share/device_passport`, vous décidez dans *Paramètres → Système → Sauvegardes* d'inclure ou non le dossier `share`, ou vous le montez sur un NAS (*Paramètres → Système → Stockage → Stockage réseau*, usage *Partage*). Un scanner mal réglé ne fera pas grossir vos sauvegardes.

```
device_passport/
├── inbox/              ← déposez vos factures ici
│   ├── _duplicates/    ← même contenu qu'une facture déjà classée
│   └── _rejected/      ← fichiers non pris en charge, et factures écartées
└── invoices/2026/      ← factures classées, une copie chacune
```

Formats acceptés : PDF, JPG, PNG. L'intégration ne supprime jamais rien.

## Confidentialité

Aucun accès à Internet, aucun compte, aucune télémétrie. Les diagnostics ne contiennent que des nombres (ni magasin, ni prix, ni lien, ni nom de fichier).

## Suppression

1. *Paramètres → Appareils et services → Device Passport → ⋮ → Supprimer*.
2. La désinstaller : *Paramètres → Marketplace → Device Passport → ⋮ → Désinstaller* (ou HACS avant 2026.11).
3. Vos fiches (`.storage/device_passport.data`) et vos fichiers de factures sont **conservés** : rajouter l'intégration les retrouve. Supprimez-les à la main si vous voulez qu'ils disparaissent.

## Développement

```bash
pip install -r requirements_test.txt
pytest --cov
ruff check custom_components/ tests/
python tools/iqs_check.py custom_components/device_passport
```

Une garde de tests fait échouer tout test où l'intégration touche au disque depuis la boucle principale.

## Contribuer

Les issues sont bienvenues. Les pull requests seulement après l'accord explicite du mainteneur dans une issue : voir [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT — voir [LICENSE](LICENSE).
