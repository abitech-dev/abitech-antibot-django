from __future__ import annotations

from collections.abc import Callable
from typing import Any
from urllib.error import URLError

import pytest
from django.core.exceptions import ImproperlyConfigured

from abitech_antibot import verify
from tests.conftest import FakeProvider


def test_pasa_con_un_token_que_el_proveedor_acepta(provider: FakeProvider) -> None:
    result = verify("token-valido", ip="203.0.113.7")

    assert result.success
    assert provider.requests == [
        {"secret": "secreto-de-prueba", "response": "token-valido", "remoteip": "203.0.113.7"}
    ]
    assert provider.urls == ["https://challenges.cloudflare.com/turnstile/v0/siteverify"]


def test_rechaza_lo_que_el_proveedor_rechaza(provider: FakeProvider) -> None:
    provider.response = {"success": False, "error-codes": ["invalid-input-response"]}

    result = verify("token-falso")

    assert not result.success
    assert result.message == "No pudimos confirmar que no es un robot. Vuelva a intentarlo."


@pytest.mark.parametrize("token", ["", "   ", None, 123])
def test_sin_token_no_llama_al_proveedor(provider: FakeProvider, token: object) -> None:
    result = verify(token)

    assert result.errors == ("missing-input-response",)
    assert result.message == "Confirme que no es un robot."
    assert provider.requests == []


def test_un_token_de_mas_de_2048_caracteres_no_se_envia(provider: FakeProvider) -> None:
    result = verify("x" * 2049)

    assert result.errors == ("invalid-input-response",)
    assert provider.requests == []


def test_el_token_vencido_o_repetido_pide_reintentar(provider: FakeProvider) -> None:
    provider.response = {"success": False, "error-codes": ["timeout-or-duplicate"]}

    assert verify("token").message == "La comprobación venció. Vuelva a intentarlo."


@pytest.mark.parametrize(
    "error", [URLError("sin red"), TimeoutError("lento"), ValueError("no es JSON")]
)
def test_si_el_proveedor_no_responde_no_pasa(provider: FakeProvider, error: Exception) -> None:
    provider.error = error

    result = verify("token")

    assert result.errors == ("provider-unavailable",)
    assert result.message == "No pudimos hacer la comprobación ahora. Inténtelo en unos minutos."


def test_rechaza_un_token_resuelto_en_otro_dominio(
    provider: FakeProvider, antibot: Callable[..., None]
) -> None:
    antibot(HOSTNAMES=["app.ejemplo.pe"])
    provider.response = {"success": True, "hostname": "sitio-ajeno.com"}

    result = verify("token")

    assert result.errors == ("hostname-mismatch",)
    assert result.message == "No pudimos confirmar que no es un robot. Vuelva a intentarlo."


def test_acepta_el_dominio_de_la_lista(
    provider: FakeProvider, antibot: Callable[..., None]
) -> None:
    antibot(HOSTNAMES=["app.ejemplo.pe"])
    provider.response = {"success": True, "hostname": "app.ejemplo.pe"}

    assert verify("token").success


def test_rechaza_otra_accion(provider: FakeProvider) -> None:
    provider.response = {"success": True, "action": "login"}

    assert verify("token", action="registro").errors == ("action-mismatch",)


def test_recaptcha_v3_rechaza_el_puntaje_bajo(
    provider: FakeProvider, antibot: Callable[..., None]
) -> None:
    antibot(PROVIDER="recaptcha_v3", MIN_SCORE=0.7)
    provider.response = {"success": True, "score": 0.3}

    result = verify("token")

    assert result.errors == ("score-too-low",)
    assert provider.urls == ["https://www.google.com/recaptcha/api/siteverify"]


def test_recaptcha_v3_sin_puntaje_no_pasa(
    provider: FakeProvider, antibot: Callable[..., None]
) -> None:
    antibot(PROVIDER="recaptcha_v3")

    assert verify("token").errors == ("score-too-low",)


def test_apagado_en_desarrollo_pasa_sin_llamar(provider: FakeProvider, settings: Any) -> None:
    settings.DEBUG = True
    settings.ANTIBOT = {"ENABLED": False}

    assert verify("").success
    assert provider.requests == []


def test_apagado_en_produccion_no_arranca(settings: Any) -> None:
    settings.ANTIBOT = {"ENABLED": False}

    with pytest.raises(ImproperlyConfigured, match="DEBUG=True"):
        verify("token")


def test_sin_clave_secreta_no_arranca(settings: Any) -> None:
    settings.ANTIBOT = {}

    with pytest.raises(ImproperlyConfigured, match="SECRET"):
        verify("token")


def test_la_clave_de_prueba_de_cloudflare_no_exige_dominio_ni_accion(
    provider: FakeProvider, antibot: Callable[..., None]
) -> None:
    """Sus respuestas no traen la acción y dicen example.com como dominio."""
    antibot(HOSTNAMES=["app.ejemplo.pe"])
    provider.response = {
        "success": True,
        "hostname": "example.com",
        "metadata": {"result_with_testing_key": True},
    }

    assert verify("XXXX.DUMMY.TOKEN.XXXX", action="registro").success


def test_sin_la_marca_de_prueba_exige_dominio_y_accion(
    provider: FakeProvider, antibot: Callable[..., None]
) -> None:
    antibot(HOSTNAMES=["app.ejemplo.pe"])
    provider.response = {"success": True, "hostname": "example.com", "metadata": {}}

    assert verify("token", action="registro").errors == ("hostname-mismatch",)
