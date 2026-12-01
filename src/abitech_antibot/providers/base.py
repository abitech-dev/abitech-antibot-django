"""Contrato que cumple todo proveedor."""

from __future__ import annotations

from typing import Protocol

from abitech_antibot.result import VerificationResult


class ProviderUnavailableError(Exception):
    """El proveedor no respondió o respondió algo ilegible."""


class Provider(Protocol):
    def verify(
        self, token: str, *, secret: str, ip: str | None, timeout: float
    ) -> VerificationResult:
        """La respuesta del proveedor, sin aplicar la política del paquete."""
        ...
