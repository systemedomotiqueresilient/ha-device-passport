# Feuille de route

Historique des versions : [CHANGELOG.md](CHANGELOG.md).

## Prévu

- **0.4.0** : page de recherche à filtres combinables (par exemple « Cloud seulement », « Home Assistant seul canal »), bascule groupée vers une liste « À remplacer » avec un motif ; l'ancien appareil passe « Retiré » (fiche et factures gardées) quand son remplaçant est rattaché ; retirer un appareil proposera aussi de retirer ses accessoires.
- Écosystèmes, lot 2 : détection des appareils HomeKit par leurs annonces sur le réseau local (mDNS), rapprochement confirmé par l'utilisateur, revérification quand la configuration d'un pont change.
- Écosystèmes, lot 3 : fiches de concentrateur (Apple TV, hub Google), « alimenté par » pour le matériel PoE, export lisible sans Home Assistant (page HTML), Matter si une voie publique existe.
- Alerte « récepteur manquant » sur les envies (pas de coordinateur Zigbee, pas de routeur de bordure Thread, pas de serveur Matter…).
- Brique du Hub SDR (socle commun `hub_sdr`), pages « Compléments » et « À propos ».
- Factures complémentaires : distinguer sur une fiche la facture de l'appareil des achats liés sans fiche propre (câbles, petit matériel).

## Idées

- Photo de l'appareil : photo de l'utilisateur, puis icône personnalisée de Zigbee2MQTT, puis image de zigbee2mqtt.io (accès à Internet sur option, téléchargée une fois, gardée localement).
- Mention « Works with Home Assistant » d'après un référentiel livré avec l'intégration.
- Factures dans le navigateur de médias ; fin de garantie dans un calendrier.
- Neutre disponible par boîtier, avec avertissement pour une envie qui demande le neutre.
- Même appareil physique vu par plusieurs intégrations (Synology DSM et emplacement de sauvegarde, Shelly natif et MQTT) : proposer de les regrouper sous une seule fiche.
- Flux de reconfiguration du dossier, avec déplacement des fichiers sur option.
- Entités (factures à classer, garanties qui se terminent).

## Écarté

- Accessoires d'accessoires : un seul niveau, un accessoire se rattache toujours à l'appareil principal (décision de Mathieu, 2026-12-27).
- Fiches pour les consommables (câbles…) : leur facture va sur la fiche de l'appareil (décision de Mathieu, 2026-12-27).

## Jalons

- 2026-12-13 : version 0.1.0 et demande d'entrée au catalogue du Marketplace.
- 2026-12-28 : entrée au catalogue du Marketplace, sur la version 0.1.1.
- 2026-12-30 : historique Git réécrit, toutes les validations signées de l'identité SDR.
- 2026-12-31 : version 0.3.0, envies et premier lot de la résilience (écosystèmes, pannes, action get_resilience).
