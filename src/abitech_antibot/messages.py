"""Mensajes para la persona, según el error del proveedor o del paquete."""

from __future__ import annotations

from collections.abc import Iterable

from django.utils.translation import gettext_lazy as _

MISSING = _("Confirme que no es un robot.")
INVALID = _("No pudimos confirmar que no es un robot. Vuelva a intentarlo.")
EXPIRED = _("La comprobación venció. Vuelva a intentarlo.")
UNAVAILABLE = _("No pudimos hacer la comprobación ahora. Inténtelo en unos minutos.")

# Dominio, acción o puntaje rechazados dicen lo mismo que un token inválido.
# Detallarlo le enseñaría al bot qué corregir.
_BY_ERROR = {
    "missing-input-response": MISSING,
    "timeout-or-duplicate": EXPIRED,
    "provider-unavailable": UNAVAILABLE,
}


def for_errors(errors: Iterable[str]) -> str:
    for error in errors:
        if error in _BY_ERROR:
            return str(_BY_ERROR[error])
    return str(INVALID)
