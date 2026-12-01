"""Comprueba un token con el proveedor configurado."""

from __future__ import annotations

import logging
from contextvars import ContextVar

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured

from abitech_antibot.conf import Config, find_problems, get_config
from abitech_antibot.providers import REGISTRY, ProviderUnavailableError
from abitech_antibot.result import VerificationResult

logger = logging.getLogger(__name__)

# Tope de Cloudflare para el token; uno más largo no se envía.
MAX_TOKEN_LENGTH = 2048

fake_result: ContextVar[VerificationResult | None] = ContextVar("fake_result", default=None)


def verify(
    token: object, *, ip: str | None = None, action: str | None = None
) -> VerificationResult:
    """Pasa si el proveedor confirma el token y la política del paquete lo admite."""
    fake = fake_result.get()
    if fake is not None:
        return fake

    config = get_config()
    problems = find_problems(config, debug=settings.DEBUG)
    if problems:
        raise ImproperlyConfigured(problems[0][1])
    if not config.enabled:
        return VerificationResult(success=True)

    if not isinstance(token, str) or not token.strip():
        return VerificationResult(success=False, errors=("missing-input-response",))
    if len(token) > MAX_TOKEN_LENGTH:
        return VerificationResult(success=False, errors=("invalid-input-response",))

    provider = REGISTRY[config.provider]
    try:
        response = provider.verify(token, secret=config.secret, ip=ip, timeout=config.timeout)
    except ProviderUnavailableError as error:
        logger.warning("El proveedor %s no respondió: %s", config.provider, error)
        return VerificationResult(success=False, errors=("provider-unavailable",))

    return apply_policy(response, config, action)


def apply_policy(
    response: VerificationResult, config: Config, action: str | None
) -> VerificationResult:
    """Lo que el proveedor aceptó pero el sitio no admite."""
    if not response.success:
        return response
    # Las claves de prueba responden example.com y sin acción; no hay qué comparar.
    if response.testing:
        return response
    if config.hostnames and response.hostname not in config.hostnames:
        return response.failed_with("hostname-mismatch")
    if action is not None and response.action != action:
        return response.failed_with("action-mismatch")
    if config.provider == "recaptcha_v3" and (
        response.score is None or response.score < config.min_score
    ):
        return response.failed_with("score-too-low")
    return response
