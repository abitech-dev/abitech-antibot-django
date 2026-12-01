from __future__ import annotations

from typing import Any

from django import forms

from abitech_antibot.forms import AntiBotField
from tests.conftest import FakeProvider


class RegistroForm(forms.Form):
    email = forms.EmailField()

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.fields["cf-turnstile-response"] = AntiBotField(action="registro", ip="203.0.113.7")


def test_el_formulario_pasa_con_token_valido(provider: FakeProvider) -> None:
    provider.response = {"success": True, "action": "registro"}
    form = RegistroForm(data={"email": "ana@ejemplo.pe", "cf-turnstile-response": "token"})

    assert form.is_valid()
    assert provider.requests[0]["remoteip"] == "203.0.113.7"


def test_sin_token_pide_la_comprobacion(provider: FakeProvider) -> None:
    form = RegistroForm(data={"email": "ana@ejemplo.pe"})

    assert not form.is_valid()
    assert form.errors["cf-turnstile-response"] == ["Confirme que no es un robot."]
    assert provider.requests == []


def test_token_rechazado_queda_en_su_campo(provider: FakeProvider) -> None:
    provider.response = {"success": False, "error-codes": ["invalid-input-response"]}
    form = RegistroForm(data={"email": "ana@ejemplo.pe", "cf-turnstile-response": "token"})

    assert not form.is_valid()
    assert form.errors.as_data()["cf-turnstile-response"][0].code == "antibot"
