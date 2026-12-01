"""Configuración del paquete, leída de ``settings.ANTIBOT``."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

PROVIDERS = ("turnstile", "recaptcha_v2", "recaptcha_v3")

DEFAULTS: Mapping[str, object] = {
    "ENABLED": True,
    "PROVIDER": "turnstile",
    "SECRET": "",
    "TIMEOUT": 5,
    "HOSTNAMES": (),
    "MIN_SCORE": 0.5,
}


@dataclass(frozen=True)
class Config:
    enabled: bool
    provider: str
    secret: str
    timeout: float
    hostnames: tuple[str, ...]
    min_score: float
    unknown_keys: tuple[str, ...] = ()


def get_config() -> Config:
    """Configuración vigente, con los valores por defecto aplicados."""
    own: Mapping[str, object] = getattr(settings, "ANTIBOT", {})
    values = {**DEFAULTS, **own}
    hostnames = values["HOSTNAMES"]
    if not isinstance(hostnames, (list, tuple)):
        raise ImproperlyConfigured("ANTIBOT['HOSTNAMES'] debe ser una lista.")
    return Config(
        enabled=bool(values["ENABLED"]),
        provider=str(values["PROVIDER"]),
        secret=str(values["SECRET"] or ""),
        timeout=_to_float("TIMEOUT", values["TIMEOUT"]),
        hostnames=tuple(str(hostname) for hostname in hostnames),
        min_score=_to_float("MIN_SCORE", values["MIN_SCORE"]),
        unknown_keys=tuple(sorted(set(own) - set(DEFAULTS))),
    )


def find_problems(config: Config, *, debug: bool) -> list[tuple[str, str]]:
    """Errores de configuración como ``(id, mensaje)``; vacía si está bien."""
    problems: list[tuple[str, str]] = []
    if config.unknown_keys:
        keys = ", ".join(config.unknown_keys)
        problems.append(("abitech_antibot.E001", f"ANTIBOT tiene claves desconocidas: {keys}."))
    if config.provider not in PROVIDERS:
        valid = ", ".join(PROVIDERS)
        problems.append(("abitech_antibot.E002", f"ANTIBOT['PROVIDER'] debe ser uno de {valid}."))
    if config.enabled and not config.secret:
        problems.append(("abitech_antibot.E003", "ANTIBOT['SECRET'] está vacío."))
    # Apagado en producción, cualquier bot pasaría el formulario sin aviso.
    if not config.enabled and not debug:
        problems.append(
            ("abitech_antibot.E004", "ANTIBOT['ENABLED'] solo puede ser False con DEBUG=True.")
        )
    return problems


def _to_float(key: str, value: object) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float, str)):
        raise ImproperlyConfigured(f"ANTIBOT['{key}'] debe ser un número.")
    try:
        return float(value)
    except ValueError as error:
        raise ImproperlyConfigured(f"ANTIBOT['{key}'] debe ser un número.") from error
