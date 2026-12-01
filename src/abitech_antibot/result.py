"""Resultado de comprobar un token."""

from __future__ import annotations

from dataclasses import dataclass

from abitech_antibot import messages


@dataclass(frozen=True)
class VerificationResult:
    success: bool
    errors: tuple[str, ...] = ()
    hostname: str | None = None
    action: str | None = None
    score: float | None = None
    # Cloudflare lo marca al responder a una de sus claves de prueba.
    testing: bool = False

    @property
    def message(self) -> str:
        """Texto para la persona; vacío si el token pasó."""
        return "" if self.success else messages.for_errors(self.errors)

    def failed_with(self, error: str) -> VerificationResult:
        """El mismo resultado, rechazado por ``error``."""
        return VerificationResult(
            success=False,
            errors=(*self.errors, error),
            hostname=self.hostname,
            action=self.action,
            score=self.score,
            testing=self.testing,
        )
