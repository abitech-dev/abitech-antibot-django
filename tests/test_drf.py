from __future__ import annotations

from typing import Any

from rest_framework import serializers
from rest_framework.test import APIRequestFactory

from abitech_antibot.drf import AntiBotField
from tests.conftest import FakeProvider


class RegistroSerializer(serializers.Serializer[Any]):
    email = serializers.EmailField()

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.fields["cf-turnstile-response"] = AntiBotField(action="registro")


def serializar(data: dict[str, str]) -> RegistroSerializer:
    request = APIRequestFactory().post("/registro", REMOTE_ADDR="198.51.100.4")
    return RegistroSerializer(data=data, context={"request": request})


def test_pasa_y_toma_la_ip_de_la_peticion(provider: FakeProvider) -> None:
    provider.response = {"success": True, "action": "registro"}
    serializer = serializar({"email": "ana@ejemplo.pe", "cf-turnstile-response": "token"})

    assert serializer.is_valid(), serializer.errors
    assert provider.requests[0]["remoteip"] == "198.51.100.4"


def test_el_token_no_sale_en_la_respuesta(provider: FakeProvider) -> None:
    provider.response = {"success": True, "action": "registro"}
    serializer = serializar({"email": "ana@ejemplo.pe", "cf-turnstile-response": "token"})

    assert serializer.is_valid()
    assert "cf-turnstile-response" not in serializer.data


def test_sin_token_lo_pide(provider: FakeProvider) -> None:
    serializer = serializar({"email": "ana@ejemplo.pe"})

    assert not serializer.is_valid()
    assert serializer.errors["cf-turnstile-response"] == ["Confirme que no es un robot."]
    assert provider.requests == []


def test_token_rechazado_lleva_el_codigo_antibot(provider: FakeProvider) -> None:
    provider.response = {"success": False, "error-codes": ["invalid-input-response"]}
    serializer = serializar({"email": "ana@ejemplo.pe", "cf-turnstile-response": "token"})

    assert not serializer.is_valid()
    assert serializer.errors["cf-turnstile-response"][0].code == "antibot"
