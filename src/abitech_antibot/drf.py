"""Campo para Django REST Framework (extra ``drf``)."""

from __future__ import annotations

from typing import Any

from rest_framework import serializers

from abitech_antibot import messages
from abitech_antibot.verification import verify


class AntiBotField(serializers.CharField):
    """Solo de escritura; toma la IP de la petición del contexto."""

    def __init__(self, *, action: str | None = None, **kwargs: Any) -> None:
        kwargs.setdefault("write_only", True)
        kwargs.setdefault(
            "error_messages", {"required": messages.MISSING, "blank": messages.MISSING}
        )
        super().__init__(**kwargs)
        self.action = action

    def to_internal_value(self, data: Any) -> str:
        token = super().to_internal_value(data)
        request = self.context.get("request")
        ip = request.META.get("REMOTE_ADDR") if request is not None else None
        result = verify(token, ip=ip, action=self.action)
        if not result.success:
            raise serializers.ValidationError(result.message, code="antibot")
        return token
