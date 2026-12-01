"""Comprobaciones de arranque (``manage.py check``)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from django.apps import AppConfig
from django.conf import settings
from django.core.checks import CheckMessage, Error

from abitech_antibot.conf import find_problems, get_config


def check_config(app_configs: Sequence[AppConfig] | None, **kwargs: Any) -> list[CheckMessage]:
    problems = find_problems(get_config(), debug=settings.DEBUG)
    return [Error(message, id=identifier) for identifier, message in problems]
