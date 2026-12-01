"""Campo para los formularios de Django."""

from __future__ import annotations

from typing import Any

from django import forms
from django.core.exceptions import ValidationError

from abitech_antibot import messages
from abitech_antibot.verification import verify


class AntiBotField(forms.CharField):
    """Pasa si el token es válido; se declara con el nombre que envía el widget."""

    widget = forms.HiddenInput

    def __init__(self, *, action: str | None = None, ip: str | None = None, **kwargs: Any) -> None:
        kwargs.setdefault("error_messages", {"required": messages.MISSING})
        super().__init__(**kwargs)
        self.action = action
        self.ip = ip

    def validate(self, value: Any) -> None:
        super().validate(value)
        result = verify(value, ip=self.ip, action=self.action)
        if not result.success:
            raise ValidationError(result.message, code="antibot")
