/* Device Passport panel. Plain web component, no build step.
 * Security: every user text goes through textContent, never innerHTML;
 * only http(s) links are rendered as links.
 */

const I18N = {
  en: {
    title: "Device Passport", devices: "Devices", invoices: "Invoices",
    search: "Search a device, brand, model, room…",
    f_all: "All devices", f_with: "With a passport", f_without: "Without a passport",
    f_orphans: "Orphan passports", passport: "Passport", no_devices: "No device.",
    back: "Back", edit: "Edit", save: "Save", cancel: "Cancel",
    delete_passport: "Delete passport",
    confirm_delete: "Delete this passport? Its invoices stay in the library.",
    identity: "Identity (from Home Assistant)", manufacturer: "Manufacturer", model: "Model",
    model_id: "Model id", serial_ha: "Serial number (HA)", firmware: "Firmware", area: "Area",
    integrations: "Integrations", purchase: "Purchase", purchase_date: "Purchase date",
    shop: "Shop or website", price: "Price", warranty_end: "End of warranty",
    serial: "Serial number (label)", warranty_left: "{n} days of warranty left",
    warranty_over: "Warranty over", plus_2y: "+2 years",
    wiring: "Wiring", w_: "Not specified / not relevant", w_neutral_required: "Neutral required",
    w_no_neutral: "No neutral", w_both: "With or without neutral",
    min_load: "Minimum load (W)", bypass: "Bypass or capacitor required",
    communication: "Communication", suggested: "Suggested by Home Assistant:",
    use_suggestion: "Use", local_control: "Local control", lc_: "Not specified",
    lc_local: "Local", lc_cloud_only: "Cloud only", lc_after_flash: "After reflashing (ESPHome, Tasmota…)",
    links: "Links", manufacturer_url: "Manufacturer page", merchant_links: "Shop pages",
    label: "Label", url: "Address (https://…)", date: "Date", add_link: "Add a shop page",
    remove: "Remove", notes: "Notes", invoices_of: "Invoices", none: "None",
    link_invoice: "Link an invoice", choose_invoice: "Choose an invoice…", link: "Link",
    open: "Open", unlink: "Unlink", upload: "Add invoices",
    drop: "Drop files here, or choose them. PDF, JPG, PNG.",
    scan_now: "Scan the inbox now", inbox_hint: "You can also drop files in: {path}",
    to_classify: "To classify", all_invoices: "All invoices",
    attach_to: "Link to…", choose_device: "Choose a device…", discard: "Set aside",
    confirm_discard: "Set this invoice aside? It is moved to inbox/_rejected, not deleted.",
    large: "Large file", linked_to: "Linked to: {names}", not_linked: "Linked to no device",
    report: "Last scan {at}: {i} filed, {d} duplicate(s) set aside, {r} refused, {w} waiting.",
    orphan: "Orphan", orphan_hint: "This device no longer exists in Home Assistant (removed or paired again). Link this passport to the new device to keep its history.",
    reattach: "Move to this device", choose_new: "Choose the new device…",
    saved: "Saved.", error: "Error: {e}", uploading: "Sending…", done: "Done.",
    too_large: "Too large, refused: {names}",
    c_ethernet: "Ethernet", c_knx: "KNX", c_modbus: "Modbus / RS485", c_wired_other: "Other wired bus",
    c_zigbee: "Zigbee", c_zwave: "Z-Wave", c_wifi: "Wi-Fi", c_bluetooth: "Bluetooth",
    c_thread: "Thread", c_matter_wifi: "Matter over Wi-Fi", c_matter_thread: "Matter over Thread",
    c_proprietary_rf: "Proprietary radio (433/868 MHz, io, RTS…)", c_other: "Other",
    count_invoices: "{n} invoice(s)", version: "Version {v}",
    hidden_count: "{n} device(s) hidden by the filters", show_hidden: "Show hidden devices",
    r_network: "Network probe", r_software: "Software or service", r_virtual: "Virtual",
    r_user_device: "Hidden by you", r_user_integration: "Integration hidden",
    display: "Display in Device Passport", shown: "Visible", hidden_by: "Hidden: {r}",
    hide_device: "Hide this device", show_device: "Always show this device",
    auto_device: "Back to automatic filters", hide_domain: "Hide every device of {d}",
    show_domain: "Stop hiding {d}", auto_domain: "Automatic filters for {d}", always_shown: "A device with a passport is never hidden.",
    e_invalid_url: "an address must start with http:// or https://", e_invalid_date: "invalid date",
    e_invalid_number: "invalid number", e_invalid_choice: "invalid choice",
    e_target_has_passport: "this device already has a passport", e_invoice_linked: "this invoice is still linked",
    product_type: "Product type", pt_: "Not specified", pt_bridge: "Bridge / hub", pt_bulb: "Bulb",
    pt_plug: "Plug", pt_switch: "Switch", pt_button: "Button / remote", pt_shutter: "Shutter module",
    pt_sensor: "Sensor", pt_heating: "Heating / thermostat", pt_camera: "Camera", pt_media: "Speaker / media",
    pt_network: "Network (router, switch, PoE injector…)", pt_power: "Power supply", pt_other: "Other",
    pt_other_text: "Which type?", suggested_type: "Suggested by Home Assistant: {t}",
    currency: "Currency", currency_ha: "{c} (Home Assistant)", variant: "Variant (colour, size…)",
    manufacturer_links: "Manufacturer pages", add_manufacturer_link: "Add a manufacturer page",
    col_variant: "Variant", col_shop: "Site", col_price: "Price", col_date: "Date",
    shop_name: "Shop", next_scan: "Next automatic scan: {t}.",
    f_manual: "Outside Home Assistant", add_manual: "Hardware outside Home Assistant",
    manual: "Outside HA", manual_identity: "Identity (entered by hand)", name: "Name",
    parent: "Accessory of", no_parent: "None (standalone)", accessory_of: "Accessory of {n}",
    parent_missing: "Parent device not found", accessories: "Accessories", no_accessory: "None", add_accessory: "Add an accessory",
    manual_hint: "For hardware Home Assistant does not know: PoE injector, power supply, unmanaged switch… Consumables such as cables need no passport: their invoice can go on the device's passport.",
    e_name_required: "a name is required", e_parent_not_found: "the parent device no longer exists",
    e_invalid_currency: "a currency is a 3-letter code (EUR, USD…)", e_passport_not_found: "passport not found",
    wishes: "Wishes", new_wish: "New wish", show_abandoned: "Show abandoned wishes",
    status: "Status", st_owned: "Owned", st_wish: "Wish", st_abandoned: "Abandoned",
    replaces: "Replaces", add_replaced: "Add a device it replaces…", replaced_by: "Planned replacement: {n}",
    bought: "I bought it", abandon: "Abandon", revive: "Back to wishes",
    wish_invoice: "An invoice is linked: has this wish been bought?",
    appeared: "This device has appeared in Home Assistant: {n}", adopt: "Move this passport to it",
    adopt_title: "Is this hardware now in Home Assistant?", adopt_pick: "Choose the device…",
    best_price: "From {p}", no_wish: "No wish yet.", wish_hint: "A wish keeps the manufacturer and shop pages of a product you are thinking of buying. Once bought, it becomes owned hardware; when it appears in Home Assistant, its passport moves to the device.",
    e_replaces_not_found: "a replaced device no longer exists",
    resilience: "Resilience", ecosystems: "Ecosystems", eco_homekit: "Apple Home (HomeKit)",
    eco_matter_apple: "Matter (Apple)", eco_matter_google: "Matter (Google)", eco_google_home: "Google Home",
    eco_alexa: "Alexa", eco_smartthings: "SmartThings", eco_other: "Other",
    scope_bridge: "This device and those that go through it", scope_direct: "This device only", inherited_from: "inherited from {n}",
    no_inherit: "Not exposed through its bridge (no inheritance)", eco_checked: "Last checked",
    offline_internet: "Without Internet", oi_: "Not specified", oi_works: "Works", oi_degraded: "Degraded",
    oi_lost: "Lost", oi_unknown: "Unknown", reflash: "Local control possible after reflashing (ESPHome, Tasmota…)",
    if_ha_down: "If Home Assistant is down", if_lan_down: "If the local network is down",
    acc_apple_home: "Apple Home", acc_google_home: "Google Home", acc_voice: "Voice assistant",
    acc_manufacturer_app: "Manufacturer app (local)", acc_physical: "Physical control (or Zigbee binding)",
    acc_other: "Other", acc_direct_remote: "Remote or sensor paired to the same bridge",
    no_access: "Nothing left", ha_only: "Home Assistant only", to_check: "To check",
    f_ha_only: "Home Assistant only (no other channel)", f_to_check: "Resilience to check",
    suggested_oi: "Suggested from the integration: {v}",
    compat: "Announced compatibility", compat_intro: "What the product sheet announces. For each ecosystem, how the product gets there.",
    compat_reminder: "Announced compatibility (product sheet)",
    ce_apple_home: "Apple Home (HomeKit)", ce_google_home: "Google Home", ce_alexa: "Alexa", ce_smartthings: "SmartThings",
    cw_: "Not specified", cw_none: "Not compatible", cw_native: "Native", cw_matter: "Through Matter", cw_bridge: "Through a bridge or hub",
    compat_ha_only: "Warning: according to its product sheet, this product would have no other channel than Home Assistant.",
    legend: "What do these answers mean?",
    res_intro: "What still works when something fails. Device Passport tests nothing: it keeps what you have checked.",
    eco_hint: "Where you can still control this device without Home Assistant. For a bridge (Hue, Aqara…), choose \"This device and those that go through it\": its devices also get this ecosystem, without ticking it on each one.",
    oi_hint: "If the box loses Internet. Works: nothing changes. Degraded: it works, but some functions are missing. Lost: it can no longer be controlled. Unknown: not tested yet.",
    access_hint: "Tick everything that still lets you use the device. Nothing ticked: to check. \"{none}\": you have checked, and nothing is left.",
    checked_hint: "Date on which you tested these answers.",
  },
  fr: {
    title: "Device Passport", devices: "Appareils", invoices: "Factures",
    search: "Chercher un appareil, une marque, un modèle, une pièce…",
    f_all: "Tous les appareils", f_with: "Avec une fiche", f_without: "Sans fiche",
    f_orphans: "Fiches orphelines", passport: "Fiche", no_devices: "Aucun appareil.",
    back: "Retour", edit: "Modifier", save: "Enregistrer", cancel: "Annuler",
    delete_passport: "Supprimer la fiche",
    confirm_delete: "Supprimer cette fiche ? Ses factures restent dans la bibliothèque.",
    identity: "Identité (d'après Home Assistant)", manufacturer: "Fabricant", model: "Modèle",
    model_id: "Référence", serial_ha: "Numéro de série (HA)", firmware: "Micrologiciel", area: "Pièce",
    integrations: "Intégrations", purchase: "Achat", purchase_date: "Date d'achat",
    shop: "Magasin ou site", price: "Prix", warranty_end: "Fin de garantie",
    serial: "Numéro de série (étiquette)", warranty_left: "Encore {n} jours de garantie",
    warranty_over: "Garantie terminée", plus_2y: "+2 ans",
    wiring: "Câblage", w_: "Non renseigné / non concerné", w_neutral_required: "Neutre obligatoire",
    w_no_neutral: "Sans neutre", w_both: "Avec ou sans neutre",
    min_load: "Charge minimale (W)", bypass: "Bypass ou condensateur requis",
    communication: "Communication", suggested: "Suggéré par Home Assistant :",
    use_suggestion: "Utiliser", local_control: "Contrôle local", lc_: "Non renseigné",
    lc_local: "Local", lc_cloud_only: "Cloud seulement", lc_after_flash: "Après reflashage (ESPHome, Tasmota…)",
    links: "Liens", manufacturer_url: "Page du fabricant", merchant_links: "Pages marchandes",
    label: "Libellé", url: "Adresse (https://…)", date: "Date", add_link: "Ajouter une page marchande",
    remove: "Retirer", notes: "Notes", invoices_of: "Factures", none: "Aucune",
    link_invoice: "Rattacher une facture", choose_invoice: "Choisir une facture…", link: "Rattacher",
    open: "Ouvrir", unlink: "Détacher", upload: "Ajouter des factures",
    drop: "Déposez des fichiers ici, ou choisissez-les. PDF, JPG, PNG.",
    scan_now: "Scanner le dossier de dépôt", inbox_hint: "Vous pouvez aussi déposer des fichiers dans : {path}",
    to_classify: "À classer", all_invoices: "Toutes les factures",
    attach_to: "Rattacher à…", choose_device: "Choisir un appareil…", discard: "Écarter",
    confirm_discard: "Écarter cette facture ? Elle est déplacée dans inbox/_rejected, pas supprimée.",
    large: "Fichier lourd", linked_to: "Rattachée à : {names}", not_linked: "Rattachée à aucun appareil",
    report: "Dernier scan {at} : {i} classée(s), {d} doublon(s) écarté(s), {r} refusée(s), {w} en attente.",
    orphan: "Orpheline", orphan_hint: "Cet appareil n'existe plus dans Home Assistant (supprimé ou réappairé). Rattachez cette fiche au nouvel appareil pour garder son historique.",
    reattach: "Déplacer vers cet appareil", choose_new: "Choisir le nouvel appareil…",
    saved: "Enregistré.", error: "Erreur : {e}", uploading: "Envoi…", done: "Terminé.",
    too_large: "Trop lourd, refusé : {names}",
    c_ethernet: "Ethernet", c_knx: "KNX", c_modbus: "Modbus / RS485", c_wired_other: "Autre bus filaire",
    c_zigbee: "Zigbee", c_zwave: "Z-Wave", c_wifi: "Wi-Fi", c_bluetooth: "Bluetooth",
    c_thread: "Thread", c_matter_wifi: "Matter over Wi-Fi", c_matter_thread: "Matter over Thread",
    c_proprietary_rf: "Radio propriétaire (433/868 MHz, io, RTS…)", c_other: "Autre",
    count_invoices: "{n} facture(s)", version: "Version {v}",
    hidden_count: "{n} appareil(s) masqué(s) par les filtres", show_hidden: "Afficher les appareils masqués",
    r_network: "Sonde réseau", r_software: "Logiciel ou service", r_virtual: "Virtuel",
    r_user_device: "Masqué par vous", r_user_integration: "Intégration masquée",
    display: "Affichage dans Device Passport", shown: "Visible", hidden_by: "Masqué : {r}",
    hide_device: "Masquer cet appareil", show_device: "Toujours afficher cet appareil",
    auto_device: "Revenir aux filtres automatiques", hide_domain: "Masquer tous les appareils de {d}",
    show_domain: "Ne plus masquer {d}", auto_domain: "Filtres automatiques pour {d}", always_shown: "Un appareil qui a une fiche n'est jamais masqué.",
    e_invalid_url: "une adresse doit commencer par http:// ou https://", e_invalid_date: "date invalide",
    e_invalid_number: "nombre invalide", e_invalid_choice: "choix invalide",
    e_target_has_passport: "cet appareil a déjà une fiche", e_invoice_linked: "cette facture est encore rattachée",
    product_type: "Type de produit", pt_: "Non renseigné", pt_bridge: "Pont / hub", pt_bulb: "Ampoule",
    pt_plug: "Prise", pt_switch: "Interrupteur", pt_button: "Bouton / télécommande", pt_shutter: "Module volet",
    pt_sensor: "Capteur", pt_heating: "Chauffage / thermostat", pt_camera: "Caméra", pt_media: "Enceinte / multimédia",
    pt_network: "Réseau (routeur, switch, injecteur PoE…)", pt_power: "Alimentation", pt_other: "Autre",
    pt_other_text: "Quel type ?", suggested_type: "Suggéré par Home Assistant : {t}",
    currency: "Monnaie", currency_ha: "{c} (Home Assistant)", variant: "Variante (couleur, taille…)",
    manufacturer_links: "Pages du fabricant", add_manufacturer_link: "Ajouter une page du fabricant",
    col_variant: "Variante", col_shop: "Site", col_price: "Prix", col_date: "Date",
    shop_name: "Site marchand", next_scan: "Prochain scan automatique : {t}.",
    f_manual: "Hors Home Assistant", add_manual: "Matériel hors Home Assistant",
    manual: "Hors HA", manual_identity: "Identité (saisie à la main)", name: "Nom",
    parent: "Accessoire de", no_parent: "Aucun (autonome)", accessory_of: "Accessoire de {n}",
    parent_missing: "Appareil parent introuvable", accessories: "Accessoires", no_accessory: "Aucun", add_accessory: "Ajouter un accessoire",
    manual_hint: "Pour le matériel que Home Assistant ne connaît pas : injecteur PoE, alimentation, switch non administrable… Les consommables comme les câbles n'ont pas besoin de fiche : leur facture peut aller sur la fiche de l'appareil.",
    e_name_required: "un nom est obligatoire", e_parent_not_found: "l'appareil parent n'existe plus",
    e_invalid_currency: "une monnaie est un code de 3 lettres (EUR, USD…)", e_passport_not_found: "fiche introuvable",
    wishes: "Envies", new_wish: "Nouvelle envie", show_abandoned: "Afficher les envies abandonnées",
    status: "Statut", st_owned: "Possédé", st_wish: "Envie", st_abandoned: "Abandonnée",
    replaces: "Remplace", add_replaced: "Ajouter un appareil remplacé…", replaced_by: "Remplacement prévu : {n}",
    bought: "Je l'ai acheté", abandon: "Abandonner", revive: "Remettre en envie",
    wish_invoice: "Une facture est rattachée : cette envie a-t-elle été achetée ?",
    appeared: "Cet appareil est apparu dans Home Assistant : {n}", adopt: "Y déplacer cette fiche",
    adopt_title: "Ce matériel est-il maintenant dans Home Assistant ?", adopt_pick: "Choisir l'appareil…",
    best_price: "À partir de {p}", no_wish: "Aucune envie pour l'instant.", wish_hint: "Une envie garde les pages fabricant et marchandes d'un produit que vous pensez acheter. Une fois acheté, il devient du matériel possédé ; quand il apparaît dans Home Assistant, sa fiche est déplacée vers l'appareil.",
    e_replaces_not_found: "un appareil remplacé n'existe plus",
    resilience: "Résilience", ecosystems: "Écosystèmes", eco_homekit: "Maison d'Apple (HomeKit)",
    eco_matter_apple: "Matter (Apple)", eco_matter_google: "Matter (Google)", eco_google_home: "Google Home",
    eco_alexa: "Alexa", eco_smartthings: "SmartThings", eco_other: "Autre",
    scope_bridge: "Cet appareil et ceux qui passent par lui", scope_direct: "Cet appareil seul", inherited_from: "hérité de {n}",
    no_inherit: "Pas exposé par son pont (pas d'héritage)", eco_checked: "Dernière vérification",
    offline_internet: "Sans Internet", oi_: "Non renseigné", oi_works: "Fonctionne", oi_degraded: "Dégradé",
    oi_lost: "Perdu", oi_unknown: "Inconnu", reflash: "Contrôle local possible après reflashage (ESPHome, Tasmota…)",
    if_ha_down: "Si Home Assistant tombe", if_lan_down: "Si le réseau local tombe",
    acc_apple_home: "Maison d'Apple", acc_google_home: "Google Home", acc_voice: "Assistant vocal",
    acc_manufacturer_app: "App du fabricant (en local)", acc_physical: "Commande physique (ou liaison Zigbee directe)",
    acc_other: "Autre", acc_direct_remote: "Télécommande ou capteur appairé au même pont",
    no_access: "Plus rien", ha_only: "Home Assistant seul", to_check: "À vérifier",
    f_ha_only: "Home Assistant seul canal", f_to_check: "Résilience à vérifier",
    suggested_oi: "Suggéré d'après l'intégration : {v}",
    compat: "Compatibilité annoncée", compat_intro: "Ce qu'annonce la fiche produit. Pour chaque écosystème, comment le produit y va.",
    compat_reminder: "Compatibilité annoncée (fiche produit)",
    ce_apple_home: "Maison d'Apple (HomeKit)", ce_google_home: "Google Home", ce_alexa: "Alexa", ce_smartthings: "SmartThings",
    cw_: "Non renseigné", cw_none: "Non compatible", cw_native: "En natif", cw_matter: "Par Matter", cw_bridge: "Par un pont ou un hub",
    compat_ha_only: "Attention : d'après sa fiche produit, ce produit n'aurait que Home Assistant comme canal.",
    legend: "Que veulent dire ces réponses ?",
    res_intro: "Ce qui marche encore en cas de panne. Device Passport ne teste rien : il garde ce que vous avez vérifié.",
    eco_hint: "Par où vous pouvez encore piloter cet appareil sans Home Assistant. Pour un pont (Hue, Aqara…), choisissez « Cet appareil et ceux qui passent par lui » : ses appareils reçoivent aussi cet écosystème, sans avoir à le cocher sur chacun.",
    oi_hint: "Si la box perd Internet. Fonctionne : rien ne change. Dégradé : il marche, mais certaines fonctions manquent. Perdu : il n'est plus pilotable. Inconnu : pas encore testé.",
    access_hint: "Cochez tout ce qui permet encore d'utiliser l'appareil. Rien de coché : à vérifier. « {none} » : vous avez vérifié, et il ne reste rien.",
    checked_hint: "Date à laquelle vous avez testé ces réponses.",
  },
};

const COMM = ["ethernet", "knx", "modbus", "wired_other", "zigbee", "zwave", "wifi",
  "bluetooth", "thread", "matter_wifi", "matter_thread", "proprietary_rf", "other"];
const WIRING = ["", "neutral_required", "no_neutral", "both"];
const ECOSYSTEMS = ["homekit", "matter_apple", "matter_google", "google_home", "alexa", "smartthings", "other"];
const COMPAT_ECOSYSTEMS = ["apple_home", "google_home", "alexa", "smartthings"];
const COMPAT_WAYS = ["", "none", "native", "matter", "bridge"];
const OFFLINE = ["", "works", "degraded", "lost", "unknown"];
const HA_ACCESS = ["apple_home", "google_home", "voice", "manufacturer_app", "physical", "other"];
const LAN_ACCESS = ["physical", "direct_remote", "other"];
const PRODUCT_TYPES = ["", "bridge", "bulb", "plug", "switch", "button", "shutter", "sensor",
  "heating", "camera", "media", "network", "power", "other"];
const CURRENCIES = ["EUR", "USD", "GBP", "CHF", "CAD"];
const MANUAL_PREFIX = "manual_";
const STATUSES = ["owned", "wish", "abandoned"];
const DOMAIN_RE = /^[a-z0-9][a-z0-9-]*(\.[a-z0-9-]+)+(\/\S*)?$/i;

function h(tag, attrs = {}, ...children) {
  const el = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs || {})) {
    if (value === undefined || value === null || value === false) continue;
    if (key.startsWith("on")) el.addEventListener(key.slice(2), value);
    else if (key === "class") el.className = value;
    else if (key in el && key !== "list") el[key] = value;
    else el.setAttribute(key, value === true ? "" : value);
  }
  for (const child of children.flat(Infinity)) {
    if (child === undefined || child === null || child === false) continue;
    el.append(child instanceof Node ? child : document.createTextNode(String(child)));
  }
  return el;
}

function safeUrl(url) {
  try {
    const parsed = new URL(url);
    return parsed.protocol === "http:" || parsed.protocol === "https:" ? parsed.href : null;
  } catch (err) {
    return null;
  }
}

function extLink(url, text) {
  const href = safeUrl(url);
  if (!href) return h("span", {}, text || url);
  return h("a", { href, target: "_blank", rel: "noopener noreferrer" }, text || href);
}

const STYLE = `
:host { display:block; min-height:100vh; background:var(--primary-background-color);
  color:var(--primary-text-color); font-family:var(--paper-font-body1_-_font-family, inherit); }
.toolbar { display:flex; align-items:center; gap:8px; height:56px; padding:0 12px;
  background:var(--app-header-background-color, var(--primary-color));
  color:var(--app-header-text-color, var(--text-primary-color)); }
.toolbar .title { font-size:20px; flex:1; }
.tabs { display:flex; gap:4px; padding:8px 12px 0; border-bottom:1px solid var(--divider-color); }
.tab { padding:10px 14px; cursor:pointer; border:none; background:none; color:inherit;
  border-bottom:2px solid transparent; font:inherit; }
.tab.active { border-bottom-color:var(--primary-color); color:var(--primary-color); }
.content { padding:12px; max-width:1000px; margin:0 auto; }
.card { background:var(--card-background-color); border-radius:var(--ha-card-border-radius, 12px);
  border:1px solid var(--divider-color); padding:12px 16px; margin:0 0 12px; }
.card h2 { font-size:16px; margin:0 0 8px; }
.row { display:flex; gap:8px; align-items:center; flex-wrap:wrap; }
.list-item { display:flex; justify-content:space-between; gap:8px; padding:10px 4px;
  border-bottom:1px solid var(--divider-color); cursor:pointer; }
.list-item:last-child { border-bottom:none; }
.muted { color:var(--secondary-text-color); font-size:13px; }
.badge { display:inline-block; font-size:12px; padding:2px 8px; border-radius:10px;
  border:1px solid var(--divider-color); margin:2px 4px 2px 0; white-space:nowrap; }
.badge.strong { border-color:var(--warning-color, #ffa600); font-weight:600; }
.badge.ok { border-color:var(--success-color, #43a047); }
.badge.alert { border-color:var(--error-color, #db4437); }
dl { display:grid; grid-template-columns:minmax(120px, 35%) 1fr; gap:4px 12px; margin:0; }
dt { color:var(--secondary-text-color); } dd { margin:0; overflow-wrap:anywhere; }
label { display:block; font-size:13px; color:var(--secondary-text-color); margin:8px 0 2px; }
input, select, textarea { font:inherit; color:var(--primary-text-color);
  background:var(--secondary-background-color, transparent); border:1px solid var(--divider-color);
  border-radius:6px; padding:6px 8px; box-sizing:border-box; max-width:100%; }
input[type=text], input[type=url], input[type=date], input[type=number], select, textarea { width:100%; }
input[type=checkbox] { width:auto; }
textarea { min-height:90px; }
button.btn { font:inherit; padding:6px 12px; border-radius:6px; cursor:pointer;
  border:1px solid var(--primary-color); background:var(--primary-color);
  color:var(--text-primary-color, #fff); }
button.btn.flat { background:none; color:var(--primary-color); }
button.btn.danger { border-color:var(--error-color, #db4437); background:none; color:var(--error-color, #db4437); }
.grid2 { display:grid; grid-template-columns:1fr 1fr; gap:0 12px; }
.checks { display:grid; grid-template-columns:repeat(auto-fill, minmax(190px, 1fr)); gap:2px 12px; }
.checks label { display:flex; gap:6px; align-items:center; color:var(--primary-text-color); margin:4px 0; }
.checks select.scope { width:auto; margin:0 0 6px 26px; font-size:13px; }
label.inline { display:flex; gap:6px; align-items:center; color:var(--primary-text-color); }
h3 { font-size:15px; font-weight:500; margin:14px 0 2px; }
.hint { font-size:13px; margin:2px 0 6px; }
details.legend { margin-top:8px; }
details.legend summary { cursor:pointer; color:var(--primary-color); font-size:14px; }
.drop { border:2px dashed var(--divider-color); border-radius:10px; padding:18px; text-align:center; }
.drop.over { border-color:var(--primary-color); }
a { color:var(--primary-color); }
.message { margin:8px 0; font-size:14px; }
.linkrow { display:grid; grid-template-columns:1fr 1fr 2fr 90px 140px auto; gap:6px; margin:4px 0; }
.linkrow.maker { grid-template-columns:1fr 3fr auto; }
.tablewrap { overflow-x:auto; }
table { border-collapse:collapse; width:100%; font-size:14px; }
th, td { text-align:left; padding:6px 8px; border-bottom:1px solid var(--divider-color); white-space:nowrap; }
th { color:var(--secondary-text-color); font-weight:500; }
@media (max-width: 700px) {
  .grid2 { grid-template-columns:1fr; }
  .linkrow, .linkrow.maker { grid-template-columns:1fr; border-bottom:1px solid var(--divider-color); padding-bottom:6px; }
  dl { grid-template-columns:1fr; } dt { margin-top:6px; }
}
`;

class DevicePassportPanel extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" });
    this._state = { view: "devices", filter: "all", search: "", selected: null, editing: false, message: "", showHidden: false };
    this._data = null;
    this._loading = false;
  }

  set hass(hass) {
    const first = !this._hass;
    this._hass = hass;
    if (this._menu) { this._menu.hass = hass; }
    if (first) this._load();
  }

  set narrow(narrow) {
    this._narrow = narrow;
    if (this._menu) this._menu.narrow = narrow;
  }

  set panel(panel) { this._panel = panel; }

  t(key, vars = {}) {
    const lang = (this._hass?.language || "en").startsWith("fr") ? "fr" : "en";
    let text = I18N[lang][key] ?? I18N.en[key] ?? key;
    for (const [k, v] of Object.entries(vars)) text = text.replace(`{${k}}`, v);
    return text;
  }

  // ------------------------------------------------------------ formatting
  // Dates and times follow the user's Home Assistant profile (language,
  // date format, time format, time zone server or local).

  _locale() {
    const locale = this._hass?.locale || {};
    return {
      language: locale.language || this._hass?.language || "en",
      date: locale.date_format || "language",
      time: locale.time_format || "language",
      zone: locale.time_zone === "server" ? this._hass?.config?.time_zone : undefined,
    };
  }

  _intlLanguage(setting) {
    const { language } = this._locale();
    return setting === "system" ? undefined : language;
  }

  _fmtDate(iso) {
    const match = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso || "");
    if (!match) return iso || "";
    const [, y, m, d] = match;
    const { date } = this._locale();
    if (date === "DMY") return `${d}/${m}/${y}`;
    if (date === "MDY") return `${m}/${d}/${y}`;
    if (date === "YMD") return `${y}-${m}-${d}`;
    try {
      return new Intl.DateTimeFormat(this._intlLanguage(date), {
        year: "numeric", month: "2-digit", day: "2-digit", timeZone: "UTC",
      }).format(new Date(Date.UTC(+y, +m - 1, +d)));
    } catch (err) {
      return `${d}/${m}/${y}`;
    }
  }

  _fmtDateTime(iso) {
    const when = new Date(iso);
    if (Number.isNaN(when.getTime())) return iso || "";
    const { zone, time } = this._locale();
    let parts;
    try {
      parts = Object.fromEntries(new Intl.DateTimeFormat("en-CA", {
        timeZone: zone, year: "numeric", month: "2-digit", day: "2-digit",
        hour: "2-digit", minute: "2-digit", second: "2-digit", hourCycle: "h23",
      }).formatToParts(when).map((p) => [p.type, p.value]));
    } catch (err) {
      return when.toLocaleString();
    }
    const day = this._fmtDate(`${parts.year}-${parts.month}-${parts.day}`);
    let hour = +parts.hour;
    let clock = `${parts.hour}:${parts.minute}:${parts.second}`;
    const twelve = time === "am_pm" || (time !== "24" && new Intl.DateTimeFormat(
      this._intlLanguage(time), { hour: "numeric" }).resolvedOptions().hour12);
    if (twelve) {
      const suffix = hour >= 12 ? "PM" : "AM";
      hour = hour % 12 || 12;
      clock = `${hour}:${parts.minute}:${parts.second} ${suffix}`;
    }
    return `${day} ${clock}`;
  }

  _currency(p) { return (p && p.currency) || this._data?.settings.currency || "EUR"; }

  _fmtMoney(value, currency) {
    if (value === null || value === undefined || value === "") return "";
    try {
      return new Intl.NumberFormat(this._locale().language, { style: "currency", currency }).format(value);
    } catch (err) {
      return `${value} ${currency}`;
    }
  }

  // A shop written as an address (domadoo.fr, https://…) becomes a link.
  _shopNode(text) {
    if (!text) return "";
    if (/^https?:\/\//i.test(text)) return extLink(text, text);
    if (DOMAIN_RE.test(text)) return extLink(`https://${text}`, text);
    return text;
  }

  _integrationName(device, domain) {
    return device?.integration_names?.[domain] || domain;
  }

  _typeLabel(p) {
    if (!p?.product_type) return "";
    if (p.product_type === "other" && p.product_type_text) return p.product_type_text;
    return this.t(`pt_${p.product_type}`);
  }

  _isManual(id) { return typeof id === "string" && id.startsWith(MANUAL_PREFIX); }

  // statuses: which manual passports to list (owned hardware by default)
  _manualItems(statuses = ["owned"]) {
    return Object.entries(this._data.passports)
      .filter(([id, p]) => this._isManual(id) && statuses.includes(p.status || "owned"))
      .map(([id, p]) => ({ id, manual: true, status: p.status || "owned", name: p.name,
        manufacturer: p.manufacturer, model: p.model, model_id: "",
        area: p.parent ? this._deviceName(p.parent) : "", parent: p.parent }));
  }

  // Save a manual passport with a few fields changed (status…)
  async _saveManual(id, changes) {
    const { invoices, snapshot, created_at, updated_at, manual, ...fields } = this._data.passports[id];
    return this._ws({ type: "device_passport/save", device_id: id, passport: { ...fields, ...changes } }, this.t("saved"));
  }

  async _load() {
    if (this._loading) return;
    this._loading = true;
    try {
      this._data = await this._hass.callWS({ type: "device_passport/data" });
    } catch (err) {
      this._state.message = this.t("error", { e: err.message || err.code || err });
    }
    this._loading = false;
    this._render();
  }

  _set(patch) {
    Object.assign(this._state, patch);
    this._render();
  }

  async _ws(msg, okMessage) {
    try {
      const result = await this._hass.callWS(msg);
      if (okMessage) this._state.message = okMessage;
      await this._load();
      return result;
    } catch (err) {
      const known = err.code && (I18N.en[`e_${err.code}`]) ? this.t(`e_${err.code}`) : null;
      this._state.message = this.t("error", { e: known || err.message || err.code || err });
      this._render();
      return undefined;
    }
  }

  async _openInvoice(sha) {
    try {
      const signed = await this._hass.callWS({
        type: "auth/sign_path", path: `/api/device_passport/invoice/${sha}`, expires: 300,
      });
      window.open(signed.path, "_blank", "noopener");
    } catch (err) {
      this._set({ message: this.t("error", { e: err.message || err }) });
    }
  }

  _device(id) { return this._data?.devices.find((d) => d.id === id); }

  _deviceName(id) {
    const device = this._device(id);
    if (device) return device.name;
    return this._data?.passports[id]?.snapshot?.name || id;
  }

  _render() {
    const root = this.shadowRoot;
    root.textContent = "";
    root.append(h("style", {}, STYLE));
    this._menu = document.createElement("ha-menu-button");
    this._menu.hass = this._hass;
    this._menu.narrow = this._narrow;
    root.append(h("div", { class: "toolbar" }, this._menu, h("div", { class: "title" }, this.t("title"))));
    root.append(h("div", { class: "tabs" },
      h("button", { class: `tab ${this._state.view === "devices" ? "active" : ""}`,
        onclick: () => this._set({ view: "devices", selected: null, editing: false, message: "" }) }, this.t("devices")),
      h("button", { class: `tab ${this._state.view === "wishes" ? "active" : ""}`,
        onclick: () => this._set({ view: "wishes", selected: null, editing: false, message: "" }) },
        this.t("wishes"), this._data ? ` (${this._manualItems(["wish"]).length})` : ""),
      h("button", { class: `tab ${this._state.view === "invoices" ? "active" : ""}`,
        onclick: () => this._set({ view: "invoices", selected: null, editing: false, message: "" }) },
        this.t("invoices"),
        this._data?.unclassified.length ? ` (${this._data.unclassified.length})` : ""),
    ));
    const content = h("div", { class: "content" });
    if (this._state.message) content.append(h("div", { class: "message" }, this._state.message));
    if (!this._data) {
      root.append(content);
      return;
    }
    if (this._state.view === "invoices") content.append(this._renderInvoices());
    else if (this._state.selected) content.append(this._renderPassport(this._state.selected));
    else if (this._state.view === "wishes") content.append(this._renderWishes());
    else content.append(this._renderDeviceList());
    content.append(h("div", { class: "muted" }, this.t("version", { v: this._data.version })));
    root.append(content);
  }

  // ---------------------------------------------------------------- devices

  _renderWishes() {
    const wrap = h("div");
    wrap.append(h("div", { class: "card" },
      h("div", { class: "muted" }, this.t("wish_hint")),
      h("div", { class: "row", style: "margin-top:8px" },
        h("button", { class: "btn", onclick: () => this._set({ selected: "new", editing: true, newParent: "", newStatus: "wish", message: "" }) },
          `+ ${this.t("new_wish")}`),
        h("label", { class: "inline" }, h("input", { type: "checkbox", checked: !!this._state.showAbandoned,
          onchange: (ev) => this._set({ showAbandoned: ev.target.checked }) }), this.t("show_abandoned")))));
    const items = this._manualItems(this._state.showAbandoned ? ["wish", "abandoned"] : ["wish"])
      .sort((a, b) => (a.name || "").localeCompare(b.name || ""));
    const list = h("div", { class: "card" });
    if (!items.length) list.append(h("div", { class: "muted" }, this.t("no_wish")));
    for (const item of items) list.append(this._deviceRow(item));
    wrap.append(list);
    return wrap;
  }

  _bestPrice(p) {
    const prices = [p.price, ...p.merchant_links.map((l) => l.price)].filter((v) => typeof v === "number");
    return prices.length ? this._fmtMoney(Math.min(...prices), this._currency(p)) : "";
  }

  _renderDeviceList() {
    const wrap = h("div");
    const listBox = h("div", { class: "card" });
    const fill = () => {
      listBox.textContent = "";
      const items = this._filteredDevices();
      if (!items.length) listBox.append(h("div", { class: "muted" }, this.t("no_devices")));
      for (const item of items) listBox.append(this._deviceRow(item));
    };
    wrap.append(h("div", { class: "card" },
      h("input", { type: "text", value: this._state.search, placeholder: this.t("search"),
        oninput: (ev) => { this._state.search = ev.target.value; fill(); } }),
      h("div", { class: "row", style: "margin-top:8px" },
        h("select", { onchange: (ev) => { this._state.filter = ev.target.value; fill(); } },
          ["all", "with", "without", "manual", "ha_only", "to_check", "orphans"].map((f) =>
            h("option", { value: f, selected: this._state.filter === f }, this.t(`f_${f}`)))),
        h("button", { class: "btn flat", onclick: () => this._set({ selected: "new", editing: true, newParent: "", newStatus: "owned", message: "" }) },
          `+ ${this.t("add_manual")}`),
      ),
      this._hiddenToggle(fill),
    ));
    fill();
    wrap.append(listBox);
    return wrap;
  }

  _hiddenToggle(fill) {
    const count = this._data.devices.filter((d) => d.hidden).length;
    if (!count) return "";
    return h("div", { class: "checks", style: "margin-top:4px" }, h("label", {},
      h("input", { type: "checkbox", checked: this._state.showHidden,
        onchange: (ev) => { this._state.showHidden = ev.target.checked; fill(); } }),
      `${this.t("show_hidden")} — ${this.t("hidden_count", { n: count })}`));
  }

  _visibleDevices() { return this._data.devices.filter((d) => !d.hidden); }

  _filteredDevices() {
    const { passports, orphans, devices } = this._data;
    const query = this._state.search.trim().toLowerCase();
    let items;
    if (this._state.filter === "orphans") {
      items = orphans.map((id) => ({ id, orphan: true, ...passports[id].snapshot, area: "" }));
    } else if (this._state.filter === "manual") {
      items = this._manualItems();
    } else if (this._state.filter === "ha_only" || this._state.filter === "to_check") {
      const wanted = this._state.filter === "ha_only" ? "lost" : "to_check";
      const ids = Object.entries(this._data.resilience || {}).filter(([, info]) => info.ha.status === wanted).map(([key]) => key);
      const byId = Object.fromEntries([...devices, ...this._manualItems()].map((d) => [d.id, d]));
      items = ids.map((key) => byId[key]).filter(Boolean).sort((a, b) => (a.name || "").localeCompare(b.name || ""));
    } else {
      items = devices.filter((d) => {
        if (d.hidden && !this._state.showHidden) return false;
        if (this._state.filter === "with") return passports[d.id];
        if (this._state.filter === "without") return !passports[d.id];
        return true;
      });
      if (this._state.filter !== "without") {
        items = [...items, ...this._manualItems()]
          .sort((a, b) => (a.name || "").localeCompare(b.name || ""));
      }
    }
    if (!query) return items;
    return items.filter((d) => [d.name, d.manufacturer, d.model, d.model_id, d.area,
      this._typeLabel(passports[d.id])].some((v) => (v || "").toLowerCase().includes(query)));
  }

  _deviceRow(item) {
    const passport = this._data.passports[item.id];
    const badges = [];
    if (item.orphan) badges.push(h("span", { class: "badge alert" }, this.t("orphan")));
    else if (item.manual && item.status === "wish") badges.push(h("span", { class: "badge strong" }, this.t("st_wish")));
    else if (item.manual && item.status === "abandoned") badges.push(h("span", { class: "badge" }, this.t("st_abandoned")));
    else if (item.manual) badges.push(h("span", { class: "badge ok" }, this.t("manual")));
    else if (passport) badges.push(h("span", { class: "badge ok" }, this.t("passport")));
    if (passport?.product_type) badges.push(h("span", { class: "badge" }, this._typeLabel(passport)));
    if (this._data.resilience?.[item.id]?.ha.status === "lost") badges.push(h("span", { class: "badge alert" }, this.t("ha_only")));
    if (passport?.invoices.length) badges.push(h("span", { class: "badge" }, this.t("count_invoices", { n: passport.invoices.length })));
    if (passport?.wiring) badges.push(h("span", { class: "badge strong" }, this.t(`w_${passport.wiring}`)));
    if (item.hidden) badges.push(h("span", { class: "badge" }, this.t("hidden_by", { r: this.t(`r_${item.hidden_reason}`) })));
    const sub = [item.manufacturer, item.model,
      item.manual && item.parent ? this.t("accessory_of", { n: item.area }) : item.area,
      item.manual && item.status !== "owned" && passport ? this._bestPrice(passport) && this.t("best_price", { p: this._bestPrice(passport) }) : "",
      item.manual && passport?.replaces?.length ? `${this.t("replaces")} : ${passport.replaces.map((r) => this._deviceName(r)).join(", ")}` : "",
    ].filter(Boolean).join(" · ");
    return h("div", { class: "list-item", onclick: () => this._set({ selected: item.id, editing: false, message: "" }) },
      h("div", {}, h("div", {}, item.name || item.id), h("div", { class: "muted" }, sub)),
      h("div", { style: "text-align:right" }, badges));
  }

  // --------------------------------------------------------------- passport

  _emptyPassport() {
    return { product_type: "", product_type_text: "", purchase_date: "", shop: "", price: null,
      currency: "", warranty_end: "", serial: "", manufacturer_links: [], merchant_links: [],
      wiring: "", min_load_w: null, bypass_required: false, communication: [], ecosystems: [], ecosystem_no_inherit: false, ecosystem_checked: "",
      offline_internet: "", reflash_possible: false, compatibility: [], if_ha_down: null, if_lan_down: null,
      notes: "", replaces: [], invoices: [] };
  }

  _renderPassport(id) {
    if (id === "new") return this._renderNewManual();
    const device = this._device(id);
    const passport = this._data.passports[id];
    const manual = this._isManual(id);
    const wrap = h("div");
    wrap.append(h("div", { class: "row", style: "margin-bottom:8px" },
      h("button", { class: "btn flat", onclick: () => this._set({ selected: null, editing: false, message: "" }) }, `← ${this.t("back")}`),
      h("strong", {}, this._deviceName(id))));
    if (manual) {
      if (!passport) return wrap;
      if (!this._state.editing) wrap.append(this._renderManualIdentity(passport), this._renderManualActions(id, passport));
    } else if (!device) wrap.append(this._renderOrphan(id));
    else wrap.append(this._renderIdentity(device, this._state.editing ? null : passport), this._renderDisplay(device));
    if (this._state.editing && (device || manual)) {
      wrap.append(this._renderForm(id, device, passport, manual));
    } else {
      wrap.append(this._renderView(id, device, passport || this._emptyPassport(), manual));
    }
    return wrap;
  }

  _renderNewManual() {
    const wrap = h("div");
    wrap.append(h("div", { class: "row", style: "margin-bottom:8px" },
      h("button", { class: "btn flat", onclick: () => this._set({ selected: null, editing: false, message: "" }) }, `← ${this.t("back")}`),
      h("strong", {}, this.t(this._state.newStatus === "wish" ? "new_wish" : "add_manual"))));
    const p = { ...this._emptyPassport(), name: "", manufacturer: "", model: "",
      parent: this._state.newParent || "", status: this._state.newStatus || "owned" };
    wrap.append(this._renderForm("new", null, p, true));
    return wrap;
  }

  _renderIdentity(device, passport) {
    const rows = [
      ["product_type", this._typeLabel(passport)], ["manufacturer", device.manufacturer], ["model", device.model], ["model_id", device.model_id],
      ["serial_ha", device.serial_number], ["firmware", device.sw_version], ["area", device.area],
      ["integrations", device.integrations.map((d) => this._integrationName(device, d)).join(", ")],
    ].filter(([, v]) => v);
    return h("div", { class: "card" }, h("h2", {}, this.t("identity")),
      h("dl", {}, rows.map(([k, v]) => [h("dt", {}, this.t(k)), h("dd", {}, v)])));
  }

  _renderManualIdentity(p) {
    const parent = p.parent ? (this._device(p.parent) ? this._deviceName(p.parent) : this.t("parent_missing")) : "";
    const rows = [["status", this.t(`st_${p.status || "owned"}`)], ["name", p.name],
      ["product_type", this._typeLabel(p)], ["manufacturer", p.manufacturer], ["model", p.model], ["parent", parent]]
      .filter(([, v]) => v);
    const card = h("div", { class: "card" }, h("h2", {}, this.t("manual_identity")),
      h("dl", {}, rows.map(([k, v]) => [h("dt", {}, this.t(k)), h("dd", {},
        k === "parent" && this._device(p.parent)
          ? h("a", { href: "#", onclick: (ev) => { ev.preventDefault(); this._set({ selected: p.parent, editing: false, message: "" }); } }, v)
          : v)])));
    return card;
  }

  // Wish actions, wish bought, hardware that appeared in Home Assistant
  _renderManualActions(id, p) {
    const wrap = h("div");
    const status = p.status || "owned";
    if (status === "wish" && p.invoices.length) {
      wrap.append(h("div", { class: "card" }, h("div", {}, this.t("wish_invoice")),
        h("button", { class: "btn", onclick: () => this._saveManual(id, { status: "owned" }) }, this.t("bought"))));
    }
    const row = h("div", { class: "row", style: "margin-bottom:12px" });
    if (status === "wish") {
      row.append(h("button", { class: "btn", onclick: async () => {
        if (await this._saveManual(id, { status: "owned" })) this._set({ editing: true });
      } }, this.t("bought")),
      h("button", { class: "btn flat", onclick: () => this._saveManual(id, { status: "abandoned" }) }, this.t("abandon")));
    } else if (status === "abandoned") {
      row.append(h("button", { class: "btn flat", onclick: () => this._saveManual(id, { status: "wish" }) }, this.t("revive")));
    }
    if (row.childNodes.length) wrap.append(row);
    if (status !== "abandoned") wrap.append(this._renderAdopt(id, p));
    return wrap;
  }

  _renderAdopt(id, p) {
    const norm = (v) => (v || "").trim().toLowerCase();
    const free = this._data.devices.filter((d) => !this._data.passports[d.id]);
    const matches = p.model ? free.filter((d) => norm(d.manufacturer) === norm(p.manufacturer)
      && [norm(d.model), norm(d.model_id)].includes(norm(p.model))) : [];
    const adopt = async (deviceId) => {
      const result = await this._ws({ type: "device_passport/adopt", manual_id: id, device_id: deviceId }, this.t("saved"));
      if (result) this._set({ view: "devices", selected: result.device_id, editing: false });
    };
    const card = h("div", { class: "card" });
    for (const device of matches) {
      card.append(h("div", { class: "row", style: "justify-content:space-between" },
        h("strong", {}, this.t("appeared", { n: device.name })),
        h("button", { class: "btn", onclick: () => adopt(device.id) }, this.t("adopt"))));
    }
    const select = h("select", {}, h("option", { value: "" }, this.t("adopt_pick")),
      free.filter((d) => !d.hidden).map((d) => h("option", { value: d.id }, [d.name, d.manufacturer, d.area].filter(Boolean).join(" · "))));
    card.append(h("label", {}, this.t("adopt_title")),
      h("div", { class: "row" }, select, h("button", { class: "btn flat", onclick: () => select.value && adopt(select.value) }, this.t("adopt"))));
    return card;
  }
  _renderDisplay(device) {
    const card = h("div", { class: "card" }, h("h2", {}, this.t("display")));
    if (this._data.passports[device.id]) {
      card.append(h("div", { class: "muted" }, this.t("always_shown")));
      return card;
    }
    card.append(h("div", { style: "margin-bottom:6px" }, device.hidden
      ? h("span", { class: "badge" }, this.t("hidden_by", { r: this.t(`r_${device.hidden_reason}`) }))
      : h("span", { class: "badge ok" }, this.t("shown"))));
    const choice = this._data.visibility.devices[device.id];
    const row = h("div", { class: "row" });
    const send = (extra, mode) => this._ws({ type: "device_passport/visibility", mode, ...extra }, this.t("saved"));
    if (choice) row.append(h("button", { class: "btn flat", onclick: () => send({ device_id: device.id }, "auto") }, this.t("auto_device")));
    if (choice !== "hide") row.append(h("button", { class: "btn flat", onclick: () => send({ device_id: device.id }, "hide") }, this.t("hide_device")));
    if (choice !== "show" && device.hidden) row.append(h("button", { class: "btn flat", onclick: () => send({ device_id: device.id }, "show") }, this.t("show_device")));
    for (const domain of device.integrations) {
      const domainChoice = this._data.visibility.domains[domain];
      const builtinHidden = device.hidden && ["network", "software", "virtual"].includes(device.hidden_reason);
      if (domainChoice === "hide") {
        row.append(h("button", { class: "btn flat", onclick: () => send({ domain }, "auto") }, this.t("show_domain", { d: this._integrationName(device, domain) })));
      } else if (domainChoice === "show") {
        row.append(h("button", { class: "btn flat", onclick: () => send({ domain }, "auto") }, this.t("auto_domain", { d: this._integrationName(device, domain) })));
      } else if (builtinHidden) {
        row.append(h("button", { class: "btn flat", onclick: () => send({ domain }, "show") }, this.t("show_domain", { d: this._integrationName(device, domain) })));
      } else {
        row.append(h("button", { class: "btn flat", onclick: () => send({ domain }, "hide") }, this.t("hide_domain", { d: this._integrationName(device, domain) })));
      }
    }
    card.append(row);
    return card;
  }

  _renderOrphan(id) {
    const free = this._visibleDevices().filter((d) => !this._data.passports[d.id]);
    const select = h("select", {}, h("option", { value: "" }, this.t("choose_new")),
      free.map((d) => h("option", { value: d.id }, [d.name, d.manufacturer, d.model].filter(Boolean).join(" · "))));
    return h("div", { class: "card" },
      h("span", { class: "badge alert" }, this.t("orphan")),
      h("p", {}, this.t("orphan_hint")),
      h("div", { class: "row" }, select,
        h("button", { class: "btn", onclick: async () => {
          if (!select.value) return;
          await this._ws({ type: "device_passport/reattach", from_device_id: id, to_device_id: select.value }, this.t("saved"));
          this._set({ selected: select.value });
        } }, this.t("reattach"))));
  }

  _warranty(passport) {
    if (!passport.warranty_end) return "";
    const end = new Date(`${passport.warranty_end}T23:59:59`);
    const days = Math.ceil((end - new Date()) / 86400000);
    return days >= 0 ? this.t("warranty_left", { n: days }) : this.t("warranty_over");
  }

  _renderView(id, device, p, manual) {
    const wrap = h("div");
    const currency = this._currency(p);
    const isWish = manual && (p.status || "owned") !== "owned";
    const purchase = [
      ["purchase_date", p.purchase_date ? this._fmtDate(p.purchase_date) : ""],
      ["shop", p.shop ? this._shopNode(p.shop) : ""],
      ["price", this._fmtMoney(p.price, currency)],
      ["warranty_end", p.warranty_end ? `${this._fmtDate(p.warranty_end)} — ${this._warranty(p)}` : ""],
      ["serial", isWish ? "" : p.serial],
    ].filter(([, v]) => v);
    const purchaseCard = h("div", { class: "card" }, h("h2", {}, this.t("purchase")),
      purchase.length ? h("dl", {}, purchase.map(([k, v]) => [h("dt", {}, this.t(k)), h("dd", {}, v)]))
        : h("div", { class: "muted" }, this.t("none")));
    if (!isWish) wrap.append(purchaseCard);

    const tech = h("div", { class: "card" }, h("h2", {}, this.t("wiring")));
    if (p.wiring) {
      tech.append(h("span", { class: "badge strong" }, `⚡ ${this.t(`w_${p.wiring}`)}`));
      if (p.min_load_w) tech.append(h("span", { class: "badge" }, `${this.t("min_load")} : ${p.min_load_w}`));
      if (p.bypass_required) tech.append(h("span", { class: "badge" }, this.t("bypass")));
    } else tech.append(h("div", { class: "muted" }, this.t("w_")));
    tech.append(h("h2", { style: "margin-top:12px" }, this.t("communication")));
    if (p.communication.length) tech.append(...p.communication.map((c) => h("span", { class: "badge" }, this.t(`c_${c}`))));
    else if (device?.suggested_communication.length) {
      tech.append(h("div", { class: "muted" }, this.t("suggested"), " ",
        device.suggested_communication.map((c) => this.t(`c_${c}`)).join(", ")));
    } else tech.append(h("div", { class: "muted" }, this.t("none")));
    wrap.append(tech, isWish ? this._renderCompat(p, true) : this._renderResilience(id, device, p, manual));
    if (!isWish && p.compatibility?.length) wrap.append(this._renderCompat(p, false));

    const links = h("div", { class: "card" }, h("h2", {}, this.t("manufacturer_links")));
    if (!p.manufacturer_links.length) links.append(h("div", { class: "muted" }, this.t("none")));
    for (const link of p.manufacturer_links) {
      links.append(h("div", {}, link.variant ? h("span", { class: "badge" }, link.variant) : "", extLink(link.url)));
    }
    links.append(h("h2", { style: "margin-top:12px" }, this.t("merchant_links")), this._merchantTable(p, currency));
    wrap.append(links);

    if (!manual && device) {
      const by = Object.entries(this._data.passports)
        .filter(([key, other]) => this._isManual(key) && (other.status || "owned") !== "abandoned" && (other.replaces || []).includes(id));
      if (by.length) {
        wrap.append(h("div", { class: "card" }, by.map(([key, other]) => h("div", {},
          h("a", { href: "#", onclick: (ev) => { ev.preventDefault(); this._set({ view: other.status === "wish" ? "wishes" : "devices", selected: key, editing: false, message: "" }); } },
            this.t("replaced_by", { n: other.name }))))));
      }
      wrap.append(this._renderAccessories(id));
    }
    if (p.replaces?.length) {
      wrap.append(h("div", { class: "card" }, h("h2", {}, this.t("replaces")),
        p.replaces.map((r) => h("div", {}, h("a", { href: "#", onclick: (ev) => { ev.preventDefault(); this._set({ view: "devices", selected: r, editing: false, message: "" }); } }, this._deviceName(r))))));
    }
    wrap.append(this._renderPassportInvoices(id, device, p, manual));
    if (p.notes) wrap.append(h("div", { class: "card" }, h("h2", {}, this.t("notes")), h("div", { style: "white-space:pre-wrap" }, p.notes)));
    if (isWish) wrap.append(purchaseCard);

    const actions = h("div", { class: "row" });
    if (device || manual) actions.append(h("button", { class: "btn", onclick: () => this._set({ editing: true, message: "" }) }, this.t("edit")));
    if (this._data.passports[id]) {
      actions.append(h("button", { class: "btn danger", onclick: async () => {
        if (!confirm(this.t("confirm_delete"))) return;
        await this._ws({ type: "device_passport/delete", device_id: id }, this.t("saved"));
        this._set({ selected: null });
      } }, this.t("delete_passport")));
    }
    wrap.append(actions);
    return wrap;
  }

  _renderResilience(id, device, p, manual) {
    const card = h("div", { class: "card" }, h("h2", {}, this.t("resilience")),
      h("div", { class: "muted hint" }, this.t("res_intro")));
    const info = this._data.resilience?.[id];
    const ecosystems = info ? info.ecosystems : (p.ecosystems || []).map((e) => ({ ...e, origin: "manual" }));
    const dl = h("dl");
    dl.append(h("dt", {}, this.t("ecosystems")), h("dd", {}, ecosystems.length
      ? ecosystems.map((e) => h("span", { class: "badge ok" }, this.t(`eco_${e.id}`),
        e.scope === "inherited" ? ` — ${this.t("inherited_from", { n: this._deviceName(e.origin) })}` : e.scope === "bridge" ? ` — ${this.t("scope_bridge")}` : ""))
      : h("span", { class: "muted" }, this.t("none"))));
    if (p.ecosystem_checked) dl.append(h("dt", {}, this.t("eco_checked")), h("dd", {}, this._fmtDate(p.ecosystem_checked)));
    const oiClass = { works: "ok", lost: "alert", degraded: "strong" }[p.offline_internet] || "";
    dl.append(h("dt", {}, this.t("offline_internet")), h("dd", {},
      p.offline_internet ? h("span", { class: `badge ${oiClass}` }, this.t(`oi_${p.offline_internet}`)) : h("span", { class: "muted" }, this.t("to_check")),
      p.reflash_possible ? h("span", { class: "badge" }, this.t("reflash")) : ""));
    const access = (value, prefix) => {
      if (value === null || value === undefined) return h("span", { class: "muted" }, this.t("to_check"));
      if (!value.length) return h("span", { class: "badge alert" }, prefix === "ha" ? this.t("ha_only") : this.t("no_access"));
      return value.map((a) => h("span", { class: "badge ok" }, this.t(`acc_${a}`)));
    };
    dl.append(h("dt", {}, this.t("if_ha_down")), h("dd", {}, access(p.if_ha_down, "ha")),
      h("dt", {}, this.t("if_lan_down")), h("dd", {}, access(p.if_lan_down, "lan")));
    card.append(dl);
    card.append(h("details", { class: "legend" }, h("summary", {}, this.t("legend")),
      h("div", { class: "muted hint" }, this.t("eco_hint")),
      h("div", { class: "muted hint" }, this.t("oi_hint")),
      h("div", { class: "muted hint" }, this.t("access_hint", { none: this.t("ha_only") }))));
    return card;
  }

  // What the product sheet announces (wishes; a reminder once owned)
  _renderCompat(p, wish) {
    const card = h("div", { class: "card" }, h("h2", {}, this.t(wish ? "compat" : "compat_reminder")));
    if (wish) card.append(h("div", { class: "muted hint" }, this.t("compat_intro")));
    const list = p.compatibility || [];
    if (wish && list.length && list.every((c) => c.via === "none")) {
      card.append(h("div", { class: "badge alert" }, this.t("compat_ha_only")));
    }
    if (!list.length) card.append(h("div", { class: "muted" }, this.t("cw_")));
    else card.append(h("dl", {}, list.map((c) => [h("dt", {}, this.t(`ce_${c.id}`)),
      h("dd", {}, h("span", { class: `badge ${c.via === "none" ? "" : "ok"}` }, this.t(`cw_${c.via}`)))])));
    return card;
  }

  _compatEditor(p) {
    p.compatibility = [...(p.compatibility || [])];
    return h("div", { class: "card" }, h("h2", {}, this.t("compat")),
      h("div", { class: "muted hint" }, this.t("compat_intro")),
      h("div", { class: "grid2" }, COMPAT_ECOSYSTEMS.map((eco) => {
        const current = p.compatibility.find((c) => c.id === eco)?.via || "";
        return h("div", {}, h("label", {}, this.t(`ce_${eco}`)),
          h("select", { onchange: (ev) => {
            p.compatibility = p.compatibility.filter((c) => c.id !== eco);
            if (ev.target.value) p.compatibility.push({ id: eco, via: ev.target.value });
          } }, COMPAT_WAYS.map((w) => h("option", { value: w, selected: current === w }, this.t(`cw_${w}`)))));
      })));
  }

  // Access lists: null = not filled in, [] = nothing left, [..] = what remains
  _accessEditor(p, key, values) {
    const box = h("div", { class: "checks" });
    const draw = () => {
      box.textContent = "";
      const current = p[key];
      box.append(...values.map((a) => h("label", {}, h("input", { type: "checkbox",
        checked: Array.isArray(current) && current.includes(a),
        onchange: (ev) => {
          const list = Array.isArray(p[key]) ? p[key].filter((x) => x !== a) : [];
          if (ev.target.checked) list.push(a);
          p[key] = list.length ? list : null;
          draw();
        } }), this.t(`acc_${a}`))),
      h("label", {}, h("input", { type: "checkbox", checked: Array.isArray(current) && !current.length,
        onchange: (ev) => { p[key] = ev.target.checked ? [] : null; draw(); } }),
        key === "if_ha_down" ? this.t("ha_only") : this.t("no_access")));
    };
    draw();
    return box;
  }

  // Shop pages as a table: always a header row and at least one row ("-" when empty).
  _merchantTable(p, currency) {
    const dash = (v) => (v === null || v === undefined || v === "" ? "-" : v);
    const rows = p.merchant_links.length ? p.merchant_links.map((link) => [
      dash(link.variant),
      extLink(link.url, link.label || null),
      dash(this._fmtMoney(link.price, currency)),
      dash(link.date ? this._fmtDate(link.date) : ""),
    ]) : [["-", "-", "-", "-"]];
    return h("div", { class: "tablewrap" }, h("table", {},
      h("thead", {}, h("tr", {}, ["col_variant", "col_shop", "col_price", "col_date"].map((k) => h("th", {}, this.t(k))))),
      h("tbody", {}, rows.map((cells) => h("tr", {}, cells.map((c) => h("td", {}, c)))))));
  }

  _renderAccessories(deviceId) {
    const card = h("div", { class: "card" }, h("h2", {}, this.t("accessories")));
    const items = this._manualItems().filter((m) => m.parent === deviceId);
    if (!items.length) card.append(h("div", { class: "muted" }, this.t("no_accessory")));
    for (const item of items) card.append(this._deviceRow(item));
    card.append(h("button", { class: "btn flat", onclick: () => this._set({ selected: "new", editing: true, newParent: deviceId, newStatus: "owned", message: "" }) },
      `+ ${this.t("add_accessory")}`));
    return card;
  }

  _warranty(passport) {
    if (!passport.warranty_end) return "";
    const end = new Date(`${passport.warranty_end}T23:59:59`);
    const days = Math.ceil((end - new Date()) / 86400000);
    return days >= 0 ? this.t("warranty_left", { n: days }) : this.t("warranty_over");
  }

  _renderPassportInvoices(id, device, p, manual) {
    const card = h("div", { class: "card" }, h("h2", {}, this.t("invoices_of")));
    const bySha = Object.fromEntries(this._data.invoices.map((i) => [i.sha256, i]));
    if (!p.invoices.length) card.append(h("div", { class: "muted" }, this.t("none")));
    for (const sha of p.invoices) {
      const inv = bySha[sha];
      if (!inv) continue;
      card.append(h("div", { class: "row", style: "justify-content:space-between; padding:4px 0" },
        h("div", {}, inv.filename, inv.linked.length > 1 ? h("span", { class: "muted" }, `  (${this.t("linked_to", { names: inv.linked.map((d) => this._deviceName(d)).join(", ") })})`) : ""),
        h("div", { class: "row" },
          h("button", { class: "btn flat", onclick: () => this._openInvoice(sha) }, this.t("open")),
          h("button", { class: "btn flat", onclick: () => this._ws({ type: "device_passport/unlink", device_id: id, sha256: sha }) }, this.t("unlink")))));
    }
    if (device || manual) {
      const choices = this._data.invoices.filter((i) => !p.invoices.includes(i.sha256));
      if (choices.length) {
        const select = h("select", {}, h("option", { value: "" }, this.t("choose_invoice")),
          choices.map((i) => h("option", { value: i.sha256 }, `${i.filename} — ${this._fmtDate(i.added_at)}${i.linked.length ? "" : " ●"}`)));
        card.append(h("label", {}, this.t("link_invoice")),
          h("div", { class: "row" }, select, h("button", { class: "btn", onclick: () => {
            if (select.value) this._ws({ type: "device_passport/link", device_id: id, sha256: select.value }, this.t("saved"));
          } }, this.t("link"))));
      }
    }
    return card;
  }

  _renderForm(id, device, passport, manual) {
    const p = JSON.parse(JSON.stringify({ ...this._emptyPassport(), ...(passport || {}) }));
    if (!passport && device?.suggested_communication.length) p.communication = [...device.suggested_communication];
    if (!passport && device?.serial_number) p.serial = device.serial_number;
    if (!passport && device?.suggested_product_type) p.product_type = device.suggested_product_type;
    const input = (key, type = "text", extra = {}) => h("input", {
      type, value: p[key] ?? "", oninput: (ev) => { p[key] = ev.target.value; }, ...extra });
    const form = h("div");
    const otherType = h("div", { style: p.product_type === "other" ? "" : "display:none" },
      h("label", {}, this.t("pt_other_text")), input("product_type_text"));
    const typeField = h("div", {}, h("label", {}, this.t("product_type")),
      h("select", { onchange: (ev) => { p.product_type = ev.target.value; otherType.style.display = p.product_type === "other" ? "" : "none"; } },
        PRODUCT_TYPES.map((t) => h("option", { value: t, selected: p.product_type === t }, this.t(`pt_${t}`)))),
      device?.suggested_product_type ? h("div", { class: "muted" }, this.t("suggested_type", { t: this.t(`pt_${device.suggested_product_type}`) })) : "");

    if (manual) {
      const parents = this._data.devices.filter((d) => !d.hidden || this._data.passports[d.id] || d.id === p.parent);
      p.replaces = [...(p.replaces || [])];
      const parentBox = h("div", { style: (p.status || "owned") === "owned" ? "" : "display:none" });
      const chips = h("div");
      const candidates = [...this._data.devices.filter((d) => !d.hidden || this._data.passports[d.id]),
        ...this._manualItems(["owned"])].filter((d) => d.id !== id)
        .sort((a, b) => (a.name || "").localeCompare(b.name || ""));
      const drawChips = () => {
        chips.textContent = "";
        p.replaces.forEach((r, index) => chips.append(h("span", { class: "badge" }, this._deviceName(r), " ",
          h("a", { href: "#", onclick: (ev) => { ev.preventDefault(); p.replaces.splice(index, 1); drawChips(); } }, "✕"))));
      };
      drawChips();
      form.append(h("div", { class: "card" }, h("h2", {}, this.t("manual_identity")),
        h("div", { class: "muted" }, this.t((p.status || "owned") === "owned" ? "manual_hint" : "wish_hint")),
        h("div", { class: "grid2" },
          h("div", {}, h("label", {}, this.t("name")), input("name", "text", { required: true })),
          h("div", {}, h("label", {}, this.t("status")),
            h("select", { onchange: (ev) => { p.status = ev.target.value; if (p.status !== "owned") p.parent = ""; parentBox.style.display = p.status === "owned" ? "" : "none"; form._showCards?.(); } },
              STATUSES.map((st) => h("option", { value: st, selected: (p.status || "owned") === st }, this.t(`st_${st}`))))),
          typeField, otherType,
          h("div", {}, h("label", {}, this.t("manufacturer")), input("manufacturer")),
          h("div", {}, h("label", {}, this.t("model")), input("model")),
          h("div", {}, h("label", {}, this.t("replaces")), chips,
            h("select", { onchange: (ev) => { if (ev.target.value && !p.replaces.includes(ev.target.value)) { p.replaces.push(ev.target.value); drawChips(); } ev.target.value = ""; } },
              h("option", { value: "" }, this.t("add_replaced")),
              candidates.map((d) => h("option", { value: d.id }, [d.name, d.manufacturer, d.area].filter(Boolean).join(" · "))))),
          h("div", {}, parentBox),
        )));
      parentBox.append(h("label", {}, this.t("parent")),
            h("select", { onchange: (ev) => { p.parent = ev.target.value; } },
              h("option", { value: "", selected: !p.parent }, this.t("no_parent")),
              parents.map((d) => h("option", { value: d.id, selected: p.parent === d.id },
                [d.name, d.manufacturer, d.area].filter(Boolean).join(" · ")))));
    }

    if (!manual) form.append(h("div", { class: "card" }, h("div", { class: "grid2" }, typeField, otherType)));
    const warranty = input("warranty_end", "date");
    const settingsCurrency = this._data.settings.currency || "EUR";
    const currencies = [...new Set([settingsCurrency, ...CURRENCIES, p.currency].filter(Boolean))];
    const serialBox = h("div", {}, h("label", {}, this.t("serial")), input("serial"));
    const purchaseTop = h("div");
    const purchaseBottom = h("div");
    const purchaseCard = h("div", { class: "card" }, h("h2", {}, this.t("purchase")),
      h("div", { class: "grid2" },
        h("div", {}, h("label", {}, this.t("purchase_date")), input("purchase_date", "date")),
        h("div", {}, h("label", {}, this.t("shop")), this._shopInput(p)),
        h("div", {}, h("label", {}, this.t("price")),
          h("div", { class: "row", style: "flex-wrap:nowrap" }, input("price", "number", { min: 0, step: "0.01" }),
            h("select", { style: "width:auto", onchange: (ev) => { p.currency = ev.target.value === settingsCurrency ? "" : ev.target.value; } },
              currencies.map((c) => h("option", { value: c, selected: (p.currency || settingsCurrency) === c },
                c === settingsCurrency ? this.t("currency_ha", { c }) : c))))),
        h("div", {}, h("label", {}, this.t("warranty_end")),
          h("div", { class: "row", style: "flex-wrap:nowrap" }, warranty,
            h("button", { class: "btn flat", onclick: () => {
              if (!p.purchase_date) return;
              const d = new Date(`${p.purchase_date}T12:00:00`);
              d.setFullYear(d.getFullYear() + 2);
              p.warranty_end = d.toISOString().slice(0, 10);
              warranty.value = p.warranty_end;
            } }, this.t("plus_2y")))),
        serialBox,
      ));
    form.append(purchaseTop);

    form.append(h("div", { class: "card" }, h("h2", {}, this.t("wiring")),
      h("select", { onchange: (ev) => { p.wiring = ev.target.value; } },
        WIRING.map((w) => h("option", { value: w, selected: p.wiring === w }, this.t(`w_${w}`)))),
      h("div", { class: "grid2" },
        h("div", {}, h("label", {}, this.t("min_load")), input("min_load_w", "number", { min: 0, step: "0.1" })),
        h("div", { class: "checks", style: "align-self:end" }, h("label", {},
          h("input", { type: "checkbox", checked: !!p.bypass_required, onchange: (ev) => { p.bypass_required = ev.target.checked; } }),
          this.t("bypass")))),
      h("h2", { style: "margin-top:12px" }, this.t("communication")),
      device?.suggested_communication.length ? h("div", { class: "muted" }, this.t("suggested"), " ",
        device.suggested_communication.map((c) => this.t(`c_${c}`)).join(", ")) : "",
      h("div", { class: "checks" }, COMM.map((c) => h("label", {},
        h("input", { type: "checkbox", checked: p.communication.includes(c), onchange: (ev) => {
          p.communication = ev.target.checked ? [...p.communication, c] : p.communication.filter((x) => x !== c);
        } }), this.t(`c_${c}`)))),
    ));

    if (!passport && device?.suggested_offline_internet) p.offline_internet = device.suggested_offline_internet;
    p.ecosystems = [...(p.ecosystems || [])];
    const ecoRows = h("div", { class: "checks" });
    const drawEco = () => {
      ecoRows.textContent = "";
      for (const eco of ECOSYSTEMS) {
        const current = p.ecosystems.find((e) => e.id === eco);
        ecoRows.append(h("div", {},
          h("label", {}, h("input", { type: "checkbox", checked: !!current, onchange: (ev) => {
            p.ecosystems = p.ecosystems.filter((e) => e.id !== eco);
            if (ev.target.checked) p.ecosystems.push({ id: eco, scope: "direct" });
            drawEco();
          } }), this.t(`eco_${eco}`)),
          current ? h("select", { class: "scope", onchange: (ev) => { current.scope = ev.target.value; } },
            ["direct", "bridge"].map((sc) => h("option", { value: sc, selected: current.scope === sc }, this.t(`scope_${sc}`)))) : ""));
      }
    };
    drawEco();
    const resilienceCard = h("div", { class: "card" }, h("h2", {}, this.t("resilience")),
      h("div", { class: "muted hint" }, this.t("res_intro")),
      h("h3", {}, this.t("ecosystems")), h("div", { class: "muted hint" }, this.t("eco_hint")), ecoRows,
      device?.via_device_id ? h("div", { class: "checks" }, h("label", {}, h("input", { type: "checkbox", checked: !!p.ecosystem_no_inherit,
        onchange: (ev) => { p.ecosystem_no_inherit = ev.target.checked; } }), this.t("no_inherit"))) : "",
      h("div", { class: "grid2" },
        h("div", {}, h("label", {}, this.t("eco_checked")), input("ecosystem_checked", "date"),
          h("div", { class: "muted hint" }, this.t("checked_hint"))),
        h("div", {}, h("label", {}, this.t("offline_internet")),
          h("select", { onchange: (ev) => { p.offline_internet = ev.target.value; } },
            OFFLINE.map((o) => h("option", { value: o, selected: (p.offline_internet || "") === o }, this.t(`oi_${o}`)))),
          device?.suggested_offline_internet ? h("div", { class: "muted" }, this.t("suggested_oi", { v: this.t(`oi_${device.suggested_offline_internet}`) })) : "",
          h("div", { class: "muted hint" }, this.t("oi_hint")))),
      h("div", { class: "checks" }, h("label", {}, h("input", { type: "checkbox", checked: !!p.reflash_possible,
        onchange: (ev) => { p.reflash_possible = ev.target.checked; } }), this.t("reflash"))),
      h("h3", {}, this.t("if_ha_down")), h("div", { class: "muted hint" }, this.t("access_hint", { none: this.t("ha_only") })),
      this._accessEditor(p, "if_ha_down", HA_ACCESS),
      h("h3", {}, this.t("if_lan_down")), h("div", { class: "muted hint" }, this.t("access_hint", { none: this.t("no_access") })),
      this._accessEditor(p, "if_lan_down", LAN_ACCESS));
    const compatCard = this._compatEditor(p);
    const showCards = () => {
      const wish = manual && (p.status || "owned") !== "owned";
      resilienceCard.style.display = wish ? "none" : "";
      compatCard.style.display = wish ? "" : "none";
      serialBox.style.display = wish ? "none" : "";
      (wish ? purchaseBottom : purchaseTop).append(purchaseCard);
    };
    showCards();
    form.append(compatCard, resilienceCard);
    form._showCards = showCards;

    const field = (obj, key, type, placeholder) => h("input", { type, value: obj[key] ?? "", placeholder,
      oninput: (ev) => { obj[key] = ev.target.value; } });
    const makerRows = h("div");
    const drawMakers = () => {
      makerRows.textContent = "";
      p.manufacturer_links.forEach((link, index) => {
        makerRows.append(h("div", { class: "linkrow maker" },
          field(link, "variant", "text", this.t("variant")), field(link, "url", "url", this.t("url")),
          h("button", { class: "btn flat", onclick: () => { p.manufacturer_links.splice(index, 1); drawMakers(); } }, this.t("remove"))));
      });
    };
    const shopRows = h("div");
    const drawShops = () => {
      shopRows.textContent = "";
      p.merchant_links.forEach((link, index) => {
        shopRows.append(h("div", { class: "linkrow" },
          field(link, "variant", "text", this.t("variant")), field(link, "label", "text", this.t("shop_name")),
          field(link, "url", "url", this.t("url")), field(link, "price", "number", this.t("price")),
          field(link, "date", "date", this.t("date")),
          h("button", { class: "btn flat", onclick: () => { p.merchant_links.splice(index, 1); drawShops(); } }, this.t("remove"))));
      });
    };
    drawMakers();
    drawShops();
    form.append(h("div", { class: "card" }, h("h2", {}, this.t("links")),
      h("label", {}, this.t("manufacturer_links")), makerRows,
      h("button", { class: "btn flat", onclick: () => { p.manufacturer_links.push({ variant: "", url: "" }); drawMakers(); } }, `+ ${this.t("add_manufacturer_link")}`),
      h("label", {}, this.t("merchant_links")), shopRows,
      h("button", { class: "btn flat", onclick: () => { p.merchant_links.push({ variant: "", label: "", url: "", price: "", date: "" }); drawShops(); } }, `+ ${this.t("add_link")}`)));

    form.append(h("div", { class: "card" }, h("h2", {}, this.t("notes")),
      h("textarea", { value: p.notes || "", oninput: (ev) => { p.notes = ev.target.value; } })));
    form.append(purchaseBottom);

    form.append(h("div", { class: "row" },
      h("button", { class: "btn", onclick: async () => {
        const { invoices, snapshot, created_at, updated_at, manual: _m, ...fields } = p;
        if (id === "new") {
          const result = await this._ws({ type: "device_passport/manual_create", passport: fields }, this.t("saved"));
          if (result) this._set({ selected: result.id, editing: false });
          return;
        }
        const result = await this._ws({ type: "device_passport/save", device_id: id, passport: fields }, this.t("saved"));
        if (result) this._set({ editing: false });
      } }, this.t("save")),
      h("button", { class: "btn flat", onclick: () => this._set({
        editing: false, message: "", selected: id === "new" ? (p.parent || null) : id }) }, this.t("cancel"))));
    return form;
  }

  _shopInput(p) {
    const shops = [...new Set(Object.values(this._data.passports).map((x) => x.shop).filter(Boolean))].sort();
    const listId = "dp-shops";
    const wrap = h("div");
    const field = h("input", { type: "text", value: p.shop || "", oninput: (ev) => { p.shop = ev.target.value; } });
    field.setAttribute("list", listId);
    wrap.append(field, h("datalist", { id: listId }, shops.map((s) => h("option", { value: s }))));
    return wrap;
  }

  // --------------------------------------------------------------- invoices

  _renderInvoices() {
    const wrap = h("div");
    const fileInput = h("input", { type: "file", multiple: true, accept: ".pdf,.jpg,.jpeg,.png", style: "display:none",
      onchange: (ev) => this._upload([...ev.target.files]) });
    const drop = h("div", { class: "drop",
      ondragover: (ev) => { ev.preventDefault(); drop.classList.add("over"); },
      ondragleave: () => drop.classList.remove("over"),
      ondrop: (ev) => { ev.preventDefault(); drop.classList.remove("over"); this._upload([...ev.dataTransfer.files]); } },
      h("div", {}, this.t("drop")),
      h("div", { class: "row", style: "justify-content:center; margin-top:8px" },
        h("button", { class: "btn", onclick: () => fileInput.click() }, this.t("upload")),
        h("button", { class: "btn flat", onclick: () => this._scanNow() }, this.t("scan_now"))),
      fileInput);
    const report = this._data.last_report;
    wrap.append(h("div", { class: "card" }, drop,
      h("div", { class: "muted", style: "margin-top:8px" }, this.t("inbox_hint", { path: this._data.settings.inbox })),
      report ? h("div", { class: "muted" }, this._reportText(report)) : ""));

    const unclassified = this._data.invoices.filter((i) => !i.linked.length);
    const classify = h("div", { class: "card" }, h("h2", {}, `${this.t("to_classify")} (${unclassified.length})`));
    if (!unclassified.length) classify.append(h("div", { class: "muted" }, this.t("none")));
    for (const inv of unclassified) classify.append(this._invoiceRow(inv, true));
    wrap.append(classify);

    const linked = this._data.invoices.filter((i) => i.linked.length);
    const all = h("div", { class: "card" }, h("h2", {}, `${this.t("all_invoices")} (${linked.length})`));
    for (const inv of linked) all.append(this._invoiceRow(inv, false));
    wrap.append(all);
    return wrap;
  }

  _invoiceRow(inv, unclassified) {
    const size = inv.size >= 1048576 ? `${(inv.size / 1048576).toFixed(1)} MB` : `${Math.max(1, Math.round(inv.size / 1024))} KB`;
    const row = h("div", { style: "padding:8px 0; border-bottom:1px solid var(--divider-color)" },
      h("div", { class: "row", style: "justify-content:space-between" },
        h("div", {}, inv.filename, inv.large ? h("span", { class: "badge strong", style: "margin-left:6px" }, this.t("large")) : ""),
        h("div", { class: "muted" }, `${this._fmtDate(inv.added_at)} · ${size}`)),
      h("div", { class: "muted" }, inv.linked.length
        ? this.t("linked_to", { names: inv.linked.map((d) => this._deviceName(d)).join(", ") })
        : this.t("not_linked")));
    const devices = [...this._data.devices.filter((d) => !d.hidden || this._data.passports[d.id]), ...this._manualItems(["owned", "wish"])]
      .filter((d) => !inv.linked.includes(d.id))
      .sort((a, b) => (a.name || "").localeCompare(b.name || ""));
    const select = h("select", {}, h("option", { value: "" }, this.t("choose_device")),
      devices.map((d) => h("option", { value: d.id }, [d.name, d.manufacturer, d.area].filter(Boolean).join(" · "))));
    const actions = h("div", { class: "row", style: "margin-top:4px" },
      h("button", { class: "btn flat", onclick: () => this._openInvoice(inv.sha256) }, this.t("open")),
      h("div", { style: "flex:1; min-width:180px" }, select),
      h("button", { class: "btn", onclick: () => {
        if (select.value) this._ws({ type: "device_passport/link", device_id: select.value, sha256: inv.sha256 }, this.t("saved"));
      } }, this.t("link")));
    if (unclassified) {
      actions.append(h("button", { class: "btn danger", onclick: () => {
        if (confirm(this.t("confirm_discard"))) this._ws({ type: "device_passport/discard", sha256: inv.sha256 }, this.t("done"));
      } }, this.t("discard")));
    }
    row.append(actions);
    return row;
  }

  async _scanNow() {
    this._set({ message: this.t("uploading") });
    const report = await this._ws({ type: "device_passport/scan" });
    if (report) this._set({ message: this._reportText(report) });
  }

  _reportText(report) {
    let text = this.t("report", { at: this._fmtDateTime(report.at), i: report.imported.length,
      d: report.duplicates.length, r: report.rejected.length, w: report.waiting });
    if (report.waiting && this._data?.next_scan_at) {
      text += ` ${this.t("next_scan", { t: this._fmtDateTime(this._data.next_scan_at) })}`;
    }
    return text;
  }

  async _upload(files) {
    if (!files.length) return;
    this._set({ message: this.t("uploading") });
    const body = new FormData();
    for (const file of files) body.append("file", file, file.name);
    try {
      const response = await this._hass.fetchWithAuth("/api/device_passport/upload", { method: "POST", body });
      if (!response.ok) throw new Error(`${response.status}`);
      const result = await response.json();
      let message = this._reportText({ ...result, waiting: 0 });
      if (result.too_large?.length) message += ` ${this.t("too_large", { names: result.too_large.join(", ") })}`;
      this._state.message = message;
      await this._load();
    } catch (err) {
      this._set({ message: this.t("error", { e: err.message || err }) });
    }
  }
}

customElements.define("device-passport-panel", DevicePassportPanel);
