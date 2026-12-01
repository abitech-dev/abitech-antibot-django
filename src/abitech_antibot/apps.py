from __future__ import annotations

from django.apps import AppConfig
from django.core import checks


class AntiBotConfig(AppConfig):
    name = "abitech_antibot"
    verbose_name = "AntiBot"

    def ready(self) -> None:
        from abitech_antibot.checks import check_config

        checks.register(check_config)
