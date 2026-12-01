"""Doble para las pruebas del proyecto que usa el paquete."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from abitech_antibot.result import VerificationResult
from abitech_antibot.verification import fake_result


@contextmanager
def fake_verification(success: bool = True, errors: tuple[str, ...] = ()) -> Iterator[None]:
    """Hace que ``verify`` devuelva este resultado sin llamar al proveedor.

    Sirve como ``with`` y como decorador de una prueba.
    """
    marker = fake_result.set(VerificationResult(success=success, errors=errors))
    try:
        yield
    finally:
        fake_result.reset(marker)
