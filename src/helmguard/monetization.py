from __future__ import annotations

import os


PRO_LICENSE_KEY_ENV = "TOOLFORGE_PRO_LICENSE_KEY"
PRO_ENABLED_ENV = "TOOLFORGE_ENABLE_PRO"
GUMROAD_URL_ENV = "TOOLFORGE_GUMROAD_URL"
STRIPE_URL_ENV = "TOOLFORGE_STRIPE_CHECKOUT_URL"


def pro_enabled() -> bool:
    toggle = os.getenv(PRO_ENABLED_ENV, "false").strip().lower()
    license_key = os.getenv(PRO_LICENSE_KEY_ENV, "").strip()
    return toggle in {"1", "true", "yes", "on"} or bool(license_key)


def upgrade_cta() -> dict[str, str]:
    return {
        "gumroad_url": os.getenv(GUMROAD_URL_ENV, "https://your-store.example.com"),
        "stripe_checkout_url": os.getenv(STRIPE_URL_ENV, "https://buy.stripe.com/your-checkout"),
        "message": "Unlock Pro for automation, exports, collaboration, and advanced templates.",
    }
