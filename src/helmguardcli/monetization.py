from __future__ import annotations

import os

PRO_LICENSE_KEY_ENV = "TOOLFORGE_PRO_LICENSE_KEY"
PRO_ENABLED_ENV = "TOOLFORGE_ENABLE_PRO"
GUMROAD_URL_ENV = "TOOLFORGE_GUMROAD_URL"
STRIPE_URL_ENV = "TOOLFORGE_STRIPE_CHECKOUT_URL"


def has_valid_license_key() -> bool:
    license_key = os.getenv(PRO_LICENSE_KEY_ENV, "").strip()
    return license_key.startswith("tfpro-") and len(license_key) >= 16


def pro_enabled() -> bool:
    toggle = os.getenv(PRO_ENABLED_ENV, "false").strip().lower()
    return toggle in {"1", "true", "yes", "on"} or has_valid_license_key()


def free_vs_pro_message() -> str:
    if pro_enabled():
        return "Pro features are enabled for this installation."
    return (
        "Free MIT core is active. Pro features stay disabled until you add "
        "TOOLFORGE_ENABLE_PRO=true or a valid TOOLFORGE_PRO_LICENSE_KEY."
    )


def upgrade_cta() -> dict[str, str]:
    return {
        "gumroad_url": os.getenv(GUMROAD_URL_ENV, "https://your-store.example.com"),
        "stripe_checkout_url": os.getenv(STRIPE_URL_ENV, "https://buy.stripe.com/your-checkout"),
        "message": "Unlock Pro for automation, exports, collaboration, and advanced templates.",
    }
