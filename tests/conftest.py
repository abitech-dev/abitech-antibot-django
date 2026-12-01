from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Any
from urllib.parse import parse_qs

import pytest


@dataclass
class FakeProvider:
    """Responde como ``siteverify`` y guarda lo que se le envió."""

    response: dict[str, Any] = field(default_factory=lambda: {"success": True})
    error: Exception | None = None
    requests: list[dict[str, str]] = field(default_factory=list)
    urls: list[str] = field(default_factory=list)

    def urlopen(self, request: Any, timeout: float) -> _Body:
        self.urls.append(request.full_url)
        sent = parse_qs(request.data.decode())
        self.requests.append({key: values[0] for key, values in sent.items()})
        if self.error is not None:
            raise self.error
        return _Body(json.dumps(self.response).encode())


class _Body:
    def __init__(self, content: bytes) -> None:
        self.content = content

    def __enter__(self) -> _Body:
        return self

    def __exit__(self, *args: object) -> None:
        return None

    def read(self, limit: int) -> bytes:
        return self.content[:limit]


@pytest.fixture
def provider(monkeypatch: pytest.MonkeyPatch) -> FakeProvider:
    fake = FakeProvider()
    monkeypatch.setattr("abitech_antibot.providers.siteverify.urlopen", fake.urlopen)
    return fake


@pytest.fixture
def antibot(settings: Any) -> Callable[..., None]:
    """Cambia claves de ``settings.ANTIBOT`` solo para la prueba."""

    def change(**values: object) -> None:
        settings.ANTIBOT = {"SECRET": "secreto-de-prueba", **values}

    return change
