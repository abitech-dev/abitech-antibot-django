"""Proveedores, cada uno con su URL de comprobación."""

from __future__ import annotations

from abitech_antibot.providers.base import Provider, ProviderUnavailableError
from abitech_antibot.providers.siteverify import SiteVerifyProvider

TURNSTILE_URL = "https://challenges.cloudflare.com/turnstile/v0/siteverify"
RECAPTCHA_URL = "https://www.google.com/recaptcha/api/siteverify"

REGISTRY: dict[str, Provider] = {
    "turnstile": SiteVerifyProvider(TURNSTILE_URL),
    "recaptcha_v2": SiteVerifyProvider(RECAPTCHA_URL),
    "recaptcha_v3": SiteVerifyProvider(RECAPTCHA_URL),
}

__all__ = ["REGISTRY", "Provider", "ProviderUnavailableError", "SiteVerifyProvider"]
