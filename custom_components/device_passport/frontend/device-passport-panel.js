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
  },
};

const COMM = ["ethernet", "knx", "modbus", "wired_other", "zigbee", "zwave", "wifi",
  "bluetooth", "thread", "matter_wifi", "matter_thread", "proprietary_rf", "other"];
const WIRING = ["", "neutral_required", "no_neutral", "both"];
const LOCAL = ["", "local", "cloud_only", "after_flash"];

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
.drop { border:2px dashed var(--divider-color); border-radius:10px; padding:18px; text-align:center; }
.drop.over { border-color:var(--primary-color); }
a { color:var(--primary-color); }
.message { margin:8px 0; font-size:14px; }
.linkrow { display:grid; grid-template-columns:1fr 2fr 90px 140px auto; gap:6px; margin:4px 0; }
@media (max-width: 700px) {
  .grid2 { grid-template-columns:1fr; }
  .linkrow { grid-template-columns:1fr; border-bottom:1px solid var(--divider-color); padding-bottom:6px; }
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
    else content.append(this._renderDeviceList());
    content.append(h("div", { class: "muted" }, this.t("version", { v: this._data.version })));
    root.append(content);
  }

  // ---------------------------------------------------------------- devices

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
          ["all", "with", "without", "orphans"].map((f) =>
            h("option", { value: f, selected: this._state.filter === f }, this.t(`f_${f}`)))),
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
    } else {
      items = devices.filter((d) => {
        if (d.hidden && !this._state.showHidden) return false;
        if (this._state.filter === "with") return passports[d.id];
        if (this._state.filter === "without") return !passports[d.id];
        return true;
      });
    }
    if (!query) return items;
    return items.filter((d) => [d.name, d.manufacturer, d.model, d.model_id, d.area]
      .some((v) => (v || "").toLowerCase().includes(query)));
  }

  _deviceRow(item) {
    const passport = this._data.passports[item.id];
    const badges = [];
    if (item.orphan) badges.push(h("span", { class: "badge alert" }, this.t("orphan")));
    else if (passport) badges.push(h("span", { class: "badge ok" }, this.t("passport")));
    if (passport?.invoices.length) badges.push(h("span", { class: "badge" }, this.t("count_invoices", { n: passport.invoices.length })));
    if (passport?.wiring) badges.push(h("span", { class: "badge strong" }, this.t(`w_${passport.wiring}`)));
    if (item.hidden) badges.push(h("span", { class: "badge" }, this.t("hidden_by", { r: this.t(`r_${item.hidden_reason}`) })));
    const sub = [item.manufacturer, item.model, item.area].filter(Boolean).join(" · ");
    return h("div", { class: "list-item", onclick: () => this._set({ selected: item.id, editing: false, message: "" }) },
      h("div", {}, h("div", {}, item.name || item.id), h("div", { class: "muted" }, sub)),
      h("div", { style: "text-align:right" }, badges));
  }

  // --------------------------------------------------------------- passport

  _emptyPassport() {
    return { purchase_date: "", shop: "", price: null, warranty_end: "", serial: "",
      manufacturer_url: "", merchant_links: [], wiring: "", min_load_w: null,
      bypass_required: false, communication: [], local_control: "", notes: "", invoices: [] };
  }

  _renderPassport(id) {
    const device = this._device(id);
    const passport = this._data.passports[id];
    const wrap = h("div");
    wrap.append(h("div", { class: "row", style: "margin-bottom:8px" },
      h("button", { class: "btn flat", onclick: () => this._set({ selected: null, editing: false, message: "" }) }, `← ${this.t("back")}`),
      h("strong", {}, this._deviceName(id))));
    if (!device) wrap.append(this._renderOrphan(id));
    else wrap.append(this._renderIdentity(device), this._renderDisplay(device));
    if (this._state.editing && device) {
      wrap.append(this._renderForm(id, device, passport));
    } else {
      wrap.append(this._renderView(id, device, passport || this._emptyPassport()));
    }
    return wrap;
  }

  _renderIdentity(device) {
    const rows = [
      ["manufacturer", device.manufacturer], ["model", device.model], ["model_id", device.model_id],
      ["serial_ha", device.serial_number], ["firmware", device.sw_version], ["area", device.area],
      ["integrations", device.integrations.join(", ")],
    ].filter(([, v]) => v);
    return h("div", { class: "card" }, h("h2", {}, this.t("identity")),
      h("dl", {}, rows.map(([k, v]) => [h("dt", {}, this.t(k)), h("dd", {}, v)])));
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
        row.append(h("button", { class: "btn flat", onclick: () => send({ domain }, "auto") }, this.t("show_domain", { d: domain })));
      } else if (domainChoice === "show") {
        row.append(h("button", { class: "btn flat", onclick: () => send({ domain }, "auto") }, this.t("auto_domain", { d: domain })));
      } else if (builtinHidden) {
        row.append(h("button", { class: "btn flat", onclick: () => send({ domain }, "show") }, this.t("show_domain", { d: domain })));
      } else {
        row.append(h("button", { class: "btn flat", onclick: () => send({ domain }, "hide") }, this.t("hide_domain", { d: domain })));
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

  _renderView(id, device, p) {
    const wrap = h("div");
    const purchase = [
      ["purchase_date", p.purchase_date], ["shop", p.shop],
      ["price", p.price !== null && p.price !== undefined ? String(p.price) : ""],
      ["warranty_end", p.warranty_end ? `${p.warranty_end} — ${this._warranty(p)}` : ""],
      ["serial", p.serial],
    ].filter(([, v]) => v);
    wrap.append(h("div", { class: "card" }, h("h2", {}, this.t("purchase")),
      purchase.length ? h("dl", {}, purchase.map(([k, v]) => [h("dt", {}, this.t(k)), h("dd", {}, v)]))
        : h("div", { class: "muted" }, this.t("none"))));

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
    tech.append(h("h2", { style: "margin-top:12px" }, this.t("local_control")));
    tech.append(p.local_control
      ? h("span", { class: `badge ${p.local_control === "cloud_only" ? "alert" : "ok"}` }, this.t(`lc_${p.local_control}`))
      : h("div", { class: "muted" }, this.t("lc_")));
    wrap.append(tech);

    const links = h("div", { class: "card" }, h("h2", {}, this.t("links")));
    if (!p.manufacturer_url && !p.merchant_links.length) links.append(h("div", { class: "muted" }, this.t("none")));
    if (p.manufacturer_url) links.append(h("div", {}, `${this.t("manufacturer_url")} : `, extLink(p.manufacturer_url)));
    for (const link of p.merchant_links) {
      const extra = [link.price !== null && link.price !== undefined ? String(link.price) : "", link.date].filter(Boolean).join(" — ");
      links.append(h("div", {}, extLink(link.url, link.label || null), extra ? h("span", { class: "muted" }, `  ${extra}`) : ""));
    }
    wrap.append(links);

    wrap.append(this._renderPassportInvoices(id, device, p));
    if (p.notes) wrap.append(h("div", { class: "card" }, h("h2", {}, this.t("notes")), h("div", { style: "white-space:pre-wrap" }, p.notes)));

    const actions = h("div", { class: "row" });
    if (device) actions.append(h("button", { class: "btn", onclick: () => this._set({ editing: true, message: "" }) }, this.t("edit")));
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

  _renderPassportInvoices(id, device, p) {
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
    if (device) {
      const choices = this._data.invoices.filter((i) => !p.invoices.includes(i.sha256));
      if (choices.length) {
        const select = h("select", {}, h("option", { value: "" }, this.t("choose_invoice")),
          choices.map((i) => h("option", { value: i.sha256 }, `${i.filename} — ${i.added_at.slice(0, 10)}${i.linked.length ? "" : " ●"}`)));
        card.append(h("label", {}, this.t("link_invoice")),
          h("div", { class: "row" }, select, h("button", { class: "btn", onclick: () => {
            if (select.value) this._ws({ type: "device_passport/link", device_id: id, sha256: select.value }, this.t("saved"));
          } }, this.t("link"))));
      }
    }
    return card;
  }

  _renderForm(id, device, passport) {
    const p = JSON.parse(JSON.stringify(passport || this._emptyPassport()));
    if (!passport && device.suggested_communication.length) p.communication = [...device.suggested_communication];
    if (!passport && device.serial_number) p.serial = device.serial_number;
    const input = (key, type = "text", extra = {}) => h("input", {
      type, value: p[key] ?? "", oninput: (ev) => { p[key] = ev.target.value; }, ...extra });
    const form = h("div");

    const warranty = input("warranty_end", "date");
    form.append(h("div", { class: "card" }, h("h2", {}, this.t("purchase")),
      h("div", { class: "grid2" },
        h("div", {}, h("label", {}, this.t("purchase_date")), input("purchase_date", "date")),
        h("div", {}, h("label", {}, this.t("shop")), this._shopInput(p)),
        h("div", {}, h("label", {}, this.t("price")), input("price", "number", { min: 0, step: "0.01" })),
        h("div", {}, h("label", {}, this.t("warranty_end")),
          h("div", { class: "row", style: "flex-wrap:nowrap" }, warranty,
            h("button", { class: "btn flat", onclick: () => {
              if (!p.purchase_date) return;
              const d = new Date(`${p.purchase_date}T12:00:00`);
              d.setFullYear(d.getFullYear() + 2);
              p.warranty_end = d.toISOString().slice(0, 10);
              warranty.value = p.warranty_end;
            } }, this.t("plus_2y")))),
        h("div", {}, h("label", {}, this.t("serial")), input("serial")),
      )));

    form.append(h("div", { class: "card" }, h("h2", {}, this.t("wiring")),
      h("select", { onchange: (ev) => { p.wiring = ev.target.value; } },
        WIRING.map((w) => h("option", { value: w, selected: p.wiring === w }, this.t(`w_${w}`)))),
      h("div", { class: "grid2" },
        h("div", {}, h("label", {}, this.t("min_load")), input("min_load_w", "number", { min: 0, step: "0.1" })),
        h("div", { class: "checks", style: "align-self:end" }, h("label", {},
          h("input", { type: "checkbox", checked: !!p.bypass_required, onchange: (ev) => { p.bypass_required = ev.target.checked; } }),
          this.t("bypass")))),
      h("h2", { style: "margin-top:12px" }, this.t("communication")),
      device.suggested_communication.length ? h("div", { class: "muted" }, this.t("suggested"), " ",
        device.suggested_communication.map((c) => this.t(`c_${c}`)).join(", ")) : "",
      h("div", { class: "checks" }, COMM.map((c) => h("label", {},
        h("input", { type: "checkbox", checked: p.communication.includes(c), onchange: (ev) => {
          p.communication = ev.target.checked ? [...p.communication, c] : p.communication.filter((x) => x !== c);
        } }), this.t(`c_${c}`)))),
      h("h2", { style: "margin-top:12px" }, this.t("local_control")),
      h("select", { onchange: (ev) => { p.local_control = ev.target.value; } },
        LOCAL.map((l) => h("option", { value: l, selected: p.local_control === l }, this.t(`lc_${l}`)))),
    ));

    const linkRows = h("div");
    const drawLinks = () => {
      linkRows.textContent = "";
      p.merchant_links.forEach((link, index) => {
        const field = (key, type, placeholder) => h("input", { type, value: link[key] ?? "", placeholder,
          oninput: (ev) => { link[key] = ev.target.value; } });
        linkRows.append(h("div", { class: "linkrow" },
          field("label", "text", this.t("label")), field("url", "url", this.t("url")),
          field("price", "number", this.t("price")), field("date", "date", this.t("date")),
          h("button", { class: "btn flat", onclick: () => { p.merchant_links.splice(index, 1); drawLinks(); } }, this.t("remove"))));
      });
    };
    drawLinks();
    form.append(h("div", { class: "card" }, h("h2", {}, this.t("links")),
      h("label", {}, this.t("manufacturer_url")), input("manufacturer_url", "url", { placeholder: this.t("url") }),
      h("label", {}, this.t("merchant_links")), linkRows,
      h("button", { class: "btn flat", onclick: () => { p.merchant_links.push({ label: "", url: "", price: "", date: "" }); drawLinks(); } }, `+ ${this.t("add_link")}`)));

    form.append(h("div", { class: "card" }, h("h2", {}, this.t("notes")),
      h("textarea", { value: p.notes || "", oninput: (ev) => { p.notes = ev.target.value; } })));

    form.append(h("div", { class: "row" },
      h("button", { class: "btn", onclick: async () => {
        const { invoices, snapshot, created_at, updated_at, ...fields } = p;
        const result = await this._ws({ type: "device_passport/save", device_id: id, passport: fields }, this.t("saved"));
        if (result) this._set({ editing: false });
      } }, this.t("save")),
      h("button", { class: "btn flat", onclick: () => this._set({ editing: false, message: "" }) }, this.t("cancel"))));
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
        h("button", { class: "btn flat", onclick: () => this._ws({ type: "device_passport/scan" }, this.t("done")) }, this.t("scan_now"))),
      fileInput);
    const report = this._data.last_report;
    wrap.append(h("div", { class: "card" }, drop,
      h("div", { class: "muted", style: "margin-top:8px" }, this.t("inbox_hint", { path: this._data.settings.inbox })),
      report ? h("div", { class: "muted" }, this.t("report", {
        at: new Date(report.at).toLocaleString(this._hass.language), i: report.imported.length,
        d: report.duplicates.length, r: report.rejected.length, w: report.waiting })) : ""));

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
        h("div", { class: "muted" }, `${inv.added_at.slice(0, 10)} · ${size}`)),
      h("div", { class: "muted" }, inv.linked.length
        ? this.t("linked_to", { names: inv.linked.map((d) => this._deviceName(d)).join(", ") })
        : this.t("not_linked")));
    const devices = this._data.devices.filter((d) => (!d.hidden || this._data.passports[d.id]) && !inv.linked.includes(d.id));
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

  async _upload(files) {
    if (!files.length) return;
    this._set({ message: this.t("uploading") });
    const body = new FormData();
    for (const file of files) body.append("file", file, file.name);
    try {
      const response = await this._hass.fetchWithAuth("/api/device_passport/upload", { method: "POST", body });
      if (!response.ok) throw new Error(`${response.status}`);
      const result = await response.json();
      let message = this.t("report", { at: new Date(result.at).toLocaleString(this._hass.language),
        i: result.imported.length, d: result.duplicates.length, r: result.rejected.length, w: 0 });
      if (result.too_large?.length) message += ` ${this.t("too_large", { names: result.too_large.join(", ") })}`;
      this._state.message = message;
      await this._load();
    } catch (err) {
      this._set({ message: this.t("error", { e: err.message || err }) });
    }
  }
}

customElements.define("device-passport-panel", DevicePassportPanel);
