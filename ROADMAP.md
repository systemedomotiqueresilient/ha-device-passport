# Feuille de route

Historique des versions : [CHANGELOG.md](CHANGELOG.md).

## Prévu

- **0.3.0** : écosystèmes et accès de secours, premier lot : marquage manuel de l'écosystème (HomeKit, Matter Apple ou Google…), héritage depuis un pont, champs « Sans Internet » (qui remplace « Contrôle local »), « Si Home Assistant tombe » et « Si le réseau local tombe », filtre « HA seul canal », action avec réponse pour les automatisations.
- Envies et achats futurs : cycle Envie → Possédé, pas encore dans Home Assistant → Possédé et rattaché ; statut « Abandonné » ; proposition de rattachement quand un appareil correspondant apparaît.
- Page de recherche à filtres combinables (par exemple « Cloud seulement »), bascule groupée vers une liste « À remplacer » ; une envie peut déclarer les appareils qu'elle remplace ; l'ancien appareil passe alors « Retiré » (fiche et factures gardées). À ce moment, retirer un appareil proposera aussi de retirer ses accessoires.
- Brique du Hub SDR (socle commun `hub_sdr`), pages « Compléments » et « À propos ».
- Factures complémentaires : distinguer sur une fiche la facture de l'appareil des achats liés sans fiche propre (câbles, petit matériel).

## Idées

- Détection des appareils HomeKit par leurs annonces sur le réseau local (mDNS), rapprochement confirmé par l'utilisateur ; fiches de concentrateur ; export lisible sans Home Assistant (page HTML) ; « alimenté par » pour le matériel PoE.
- Alerte « récepteur manquant » sur les envies (pas de coordinateur Zigbee, pas de routeur de bordure Thread, pas de serveur Matter…).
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
