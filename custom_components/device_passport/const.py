"""Constants for Device Passport."""

from __future__ import annotations

from typing import Final

DOMAIN: Final = "device_passport"
VERSION: Final = "0.3.2"

# Options
CONF_STORAGE_PATH: Final = "storage_path"
CONF_SCAN_INTERVAL: Final = "scan_interval"
CONF_SIZE_WARNING: Final = "size_warning"

DEFAULT_SHARE_PATH: Final = "/share/device_passport"
DEFAULT_SCAN_INTERVAL: Final = 5  # minutes
DEFAULT_SIZE_WARNING: Final = 10  # MB
MIN_SCAN_INTERVAL: Final = 1
MAX_SCAN_INTERVAL: Final = 60
MIN_SIZE_WARNING: Final = 1
MAX_SIZE_WARNING: Final = 200

# Hard limit for one uploaded file (bytes)
MAX_UPLOAD_BYTES: Final = 100 * 1024 * 1024

# Storage (.storage) for the light metadata
STORAGE_KEY: Final = f"{DOMAIN}.data"
STORAGE_VERSION: Final = 1

# Folder layout inside the storage path
DIR_INBOX: Final = "inbox"
DIR_INVOICES: Final = "invoices"
DIR_DUPLICATES: Final = "_duplicates"  # inside inbox
DIR_REJECTED: Final = "_rejected"  # inside inbox

ALLOWED_EXTENSIONS: Final = {
    ".pdf": "application/pdf",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
}

# Frontend
PANEL_URL_PATH: Final = "device-passport"
PANEL_ELEMENT: Final = "device-passport-panel"
PANEL_ICON: Final = "mdi:passport"
PANEL_TITLE: Final = "Device Passport"
STATIC_URL: Final = "/device_passport_static"

# HTTP API
UPLOAD_URL: Final = "/api/device_passport/upload"
INVOICE_URL: Final = "/api/device_passport/invoice/{sha}"

# Repairs
ISSUE_TO_CLASSIFY: Final = "invoices_to_classify"

# Passport field values
WIRING_VALUES: Final = ("", "neutral_required", "no_neutral", "both")
# 0.1/0.2 "local control" values, converted to OFFLINE_INTERNET when loaded
LEGACY_LOCAL_CONTROL: Final = {"local": "works", "cloud_only": "lost", "after_flash": "lost"}

# Resilience (0.3.0): what still works when something fails
ECOSYSTEMS: Final = (
    "homekit",
    "matter_apple",
    "matter_google",
    "google_home",
    "alexa",
    "smartthings",
    "other",
)
ECOSYSTEM_SCOPES: Final = ("bridge", "direct")
# What a product sheet announces (wishes): ecosystem and how the product gets there
COMPAT_ECOSYSTEMS: Final = ("apple_home", "google_home", "alexa", "smartthings")
COMPAT_WAYS: Final = ("none", "native", "matter", "bridge")
OFFLINE_INTERNET_VALUES: Final = ("", "works", "degraded", "lost", "unknown")
# Ways to use a device when Home Assistant is down
HA_DOWN_ACCESS: Final = (
    "apple_home",
    "google_home",
    "voice",
    "manufacturer_app",
    "physical",
    "other",
)
# Ways to use a device when the local network is down
LAN_DOWN_ACCESS: Final = ("physical", "direct_remote", "other")
OUTAGES: Final = ("internet", "ha", "lan")
SERVICE_GET_RESILIENCE: Final = "get_resilience"
COMMUNICATION_VALUES: Final = (
    "ethernet",
    "knx",
    "modbus",
    "wired_other",
    "zigbee",
    "zwave",
    "wifi",
    "bluetooth",
    "thread",
    "matter_wifi",
    "matter_thread",
    "proprietary_rf",
    "other",
)

PRODUCT_TYPES: Final = (
    "",
    "bridge",
    "bulb",
    "plug",
    "switch",
    "button",
    "shutter",
    "sensor",
    "heating",
    "camera",
    "media",
    "network",
    "power",
    "other",
)

# Status of a manual passport: owned hardware, wish (future purchase), abandoned wish
MANUAL_STATUSES: Final = ("owned", "wish", "abandoned")
MAX_REPLACES: Final = 10

# Passports of hardware Home Assistant does not know (keys of the store)
MANUAL_PREFIX: Final = "manual_"

# Pause between the two readings of a manual scan (seconds)
SCAN_RECHECK_SECONDS: Final = 2.0

DATA_GLOBAL: Final = f"{DOMAIN}_global"
