from __future__ import annotations

from typing import Any

import pytest
from django.core.exceptions import ImproperlyConfigured
from django.core.management import call_command
from django.core.management.base import SystemCheckError

from abitech_antibot.conf import find_problems, get_config


def problemas(settings: Any, debug: bool = False, **antibot: object) -> list[str]:
    settings.ANTIBOT = {"SECRET": "clave", **antibot}
    return [identifier for identifier, _ in find_problems(get_config(), debug=debug)]


def test_la_configuracion_minima_no_tiene_problemas(settings: Any) -> None:
    assert problemas(settings) == []


def test_avisa_una_clave_mal_escrita(settings: Any) -> None:
    assert problemas(settings, PROVIDR="turnstile") == ["abitech_antibot.E001"]


def test_avisa_un_proveedor_desconocido(settings: Any) -> None:
    assert problemas(settings, PROVIDER="hcaptcha") == ["abitech_antibot.E002"]


def test_avisa_la_clave_secreta_vacia(settings: Any) -> None:
    assert problemas(settings, SECRET="") == ["abitech_antibot.E003"]


def test_apagado_solo_se_admite_con_debug(settings: Any) -> None:
    assert problemas(settings, ENABLED=False) == ["abitech_antibot.E004"]
    assert problemas(settings, debug=True, ENABLED=False) == []


@pytest.mark.parametrize(("clave", "valor"), [("TIMEOUT", "rápido"), ("MIN_SCORE", True)])
def test_rechaza_un_numero_invalido(settings: Any, clave: str, valor: object) -> None:
    settings.ANTIBOT = {"SECRET": "clave", clave: valor}

    with pytest.raises(ImproperlyConfigured, match=clave):
        get_config()


def test_rechaza_hostnames_que_no_son_lista(settings: Any) -> None:
    settings.ANTIBOT = {"SECRET": "clave", "HOSTNAMES": "app.ejemplo.pe"}

    with pytest.raises(ImproperlyConfigured, match="HOSTNAMES"):
        get_config()


def test_manage_check_falla_si_esta_apagado_en_produccion(settings: Any) -> None:
    settings.ANTIBOT = {"SECRET": "clave", "ENABLED": False}

    with pytest.raises(SystemCheckError, match=r"abitech_antibot\.E004"):
        call_command("check")
