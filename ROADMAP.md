# Roadmap

Ideas validated or under study (see the project card in the agents' Evernote notebook, note 22).

## Next
- Hub SDR brick (shared `hub_sdr` core), "Complements" and "About" pages.
- Admin phone convention (`admin_phone.py`) for notifications.
- Wishes / future purchases / thoughts: lifecycle Wish → Owned, not yet in HA → Owned and linked; "Abandoned" status; automatic linking proposal when a matching device appears.
- Search page with combinable filters (e.g. "cloud only"), bulk action "Mark as to replace" (optional reason); a wish can declare which device(s) it replaces; once the wish is owned and linked, the old device can be marked "Retired" (passport and invoices kept as history).
- Alert "receiver missing" on wishes (no Zigbee coordinator, no Thread border router, no Matter server…).
- Device photo: user photo, then Zigbee2MQTT custom icon, then zigbee2mqtt.io image (opt-in internet access, downloaded once, stored locally).
- "Works with Home Assistant" mention: certified device / partner brand, from a referential shipped with the integration.
- Invoices in the media browser (media source); end of warranty as a calendar.
- Neutral available per wall box, with a warning for a wish that needs a neutral.

## Filters
- Same physical device seen by several integrations (Synology DSM + backup location, ZBT-2 radio + hardware, Shelly native + MQTT): suggest grouping them under one passport.
- Built-in lists enriched from user feedback.

## Later
- Reconfiguration flow for the folder, with optional move of the files.
- Entities (invoices to classify, warranties ending soon).
