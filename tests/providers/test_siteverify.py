from __future__ import annotations

import pytest

from abitech_antibot.providers import ProviderUnavailableError, SiteVerifyProvider
from tests.conftest import FakeProvider

URL = "https://proveedor.test/siteverify"


def comprobar(ip: str | None = None) -> object:
    return SiteVerifyProvider(URL).verify("token", secret="clave", ip=ip, timeout=5)


def test_sin_ip_no_envia_remoteip(provider: FakeProvider) -> None:
    comprobar()

    assert provider.requests == [{"secret": "clave", "response": "token"}]


def test_lee_dominio_accion_y_puntaje(provider: FakeProvider) -> None:
    provider.response = {
        "success": True,
        "hostname": "app.ejemplo.pe",
        "action": "registro",
        "score": 0.9,
    }

    result = SiteVerifyProvider(URL).verify("token", secret="clave", ip=None, timeout=5)

    assert (result.hostname, result.action, result.score) == ("app.ejemplo.pe", "registro", 0.9)


def test_solo_success_true_cuenta_como_aceptado(provider: FakeProvider) -> None:
    provider.response = {"success": "true"}

    result = SiteVerifyProvider(URL).verify("token", secret="clave", ip=None, timeout=5)

    assert not result.success


def test_una_respuesta_que_no_es_objeto_es_un_proveedor_caido(provider: FakeProvider) -> None:
    provider.response = ["no", "es", "objeto"]  # type: ignore[assignment] # forma inválida a propósito

    with pytest.raises(ProviderUnavailableError):
        comprobar()
