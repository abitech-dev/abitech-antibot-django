from __future__ import annotations

from abitech_antibot import verify
from abitech_antibot.testing import fake_verification
from tests.conftest import FakeProvider


def test_el_doble_responde_sin_llamar_al_proveedor(provider: FakeProvider) -> None:
    with fake_verification(success=False, errors=("timeout-or-duplicate",)):
        result = verify("token")

    assert result.errors == ("timeout-or-duplicate",)
    assert provider.requests == []


def test_al_salir_vuelve_al_proveedor(provider: FakeProvider) -> None:
    with fake_verification():
        pass

    verify("token")

    assert len(provider.requests) == 1


@fake_verification()
def test_sirve_como_decorador() -> None:
    assert verify("").success
