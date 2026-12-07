"""Internal filters: hide automatically what is not a physical device.

A device is hidden automatically only when *all* its integrations are of a
non-hardware kind (network probe, software, virtual), or when its model says
so (backup storage location, Zigbee2MQTT bridge, QEMU disk…). A device known
by a hardware integration too always stays visible.

Order of precedence:
1. a passport exists → always visible;
2. the user's choice for this device (show / hide);
3. the user's choice for one of its integrations (hide wins over show);
4. the built-in rules below.
"""

from __future__ import annotations

from typing import Any

# Network probes: they describe a host, not a device you bought.
NETWORK_DOMAINS = frozenset(
    {
        "ping",
        "wake_on_lan",
        "nmap_tracker",
        "ping_tracker",
        "dhcp",
        "upnp",
    }
)

# Software, services, weather, helpers, and the SDR integrations themselves.
SOFTWARE_DOMAINS = frozenset(
    {
        # Home Assistant itself
        "backup",
        "cloud",
        "hassio",
        "hacs",
        "folder_watcher",
        "local_calendar",
        "local_todo",
        "schedule",
        "template",
        "group",
        "derivative",
        "integration",
        "min_max",
        "statistics",
        "threshold",
        "trend",
        "utility_meter",
        "filter",
        "history_stats",
        "workday",
        "sun",
        "moon",
        "season",
        "uptime",
        "version",
        "systemmonitor",
        "command_line",
        "rest",
        "scrape",
        "mqtt_statestream",
        "spook",
        "watchman",
        # Weather and environment services
        "met",
        "meteo_france",
        "open_meteo",
        "openweathermap",
        "forecast_solar",
        "airvisual",
        "waqi",
        # Community software
        "sentinel",
        "icloud3",
        "backup_checkup",
        "backupcheckup",
        "hestia",
        "hestia_fb",
        # SDR integrations
        "device_passport",
        "entity_brief",
        "entity_inventory",
        "partition_map",
        "package_keeper",
        "outdoor_brief",
        "bug_beacon",
        "sentinel_report",
        "battery_brief",
        "deferred_restart",
        "shift_planner",
        "lan_notifier",
        "hub_sdr",
        "sdr_hub",
    }
)

# Virtualisation: VMs, containers, hypervisor views.
VIRTUAL_DOMAINS = frozenset({"proxmoxve", "proxmox", "vmware", "virtualbox"})

VIRTUAL_WORDS = ("qemu", "vmware", "virtualbox", "virtual machine", "virtual cpu", "kvm")

# (manufacturer contains, model contains) -> reason. Empty string = any.
MODEL_RULES: tuple[tuple[str, str, str], ...] = (
    ("", "backup storage location", "software"),
    ("zigbee2mqtt", "bridge", "software"),
    ("", "folder watcher", "software"),
    ("", "marine weather", "software"),
    ("", "outdoor environment", "software"),
    ("", "backup health", "software"),
)

REASONS = ("network", "software", "virtual", "user_device", "user_integration")


def builtin_reason(manufacturer: str, model: str, domains: list[str]) -> str | None:
    """Reason to hide from the built-in rules, or None to keep visible."""
    maker = manufacturer.casefold()
    mod = model.casefold()
    for rule_maker, rule_model, reason in MODEL_RULES:
        if rule_maker in maker and rule_model in mod:
            return reason
    if any(word in maker or word in mod for word in VIRTUAL_WORDS):
        return "virtual"
    reason = None
    if domains:
        if all(d in VIRTUAL_DOMAINS for d in domains):
            reason = "virtual"
        elif all(d in NETWORK_DOMAINS for d in domains):
            reason = "network"
        elif all(d in SOFTWARE_DOMAINS | NETWORK_DOMAINS | VIRTUAL_DOMAINS for d in domains):
            reason = "software"
    return reason


def visibility(
    device: dict[str, Any],
    has_passport: bool,
    settings: dict[str, dict[str, str]],
) -> tuple[bool, str | None]:
    """Return (hidden, reason) for a device of the panel list."""
    if has_passport:
        return (False, None)
    choice = settings.get("devices", {}).get(device["id"])
    if choice == "show":
        return (False, None)
    if choice == "hide":
        return (True, "user_device")
    domain_choices = settings.get("domains", {})
    domains = device["integrations"]
    if any(domain_choices.get(d) == "hide" for d in domains):
        return (True, "user_integration")
    remaining = [d for d in domains if domain_choices.get(d) != "show"]
    if domains and not remaining:
        return (False, None)
    reason = builtin_reason(device["manufacturer"], device["model"], remaining)
    return (reason is not None, reason)
