"""Turnstile y reCAPTCHA comparten la forma de ``siteverify``."""

from __future__ import annotations

import json
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from abitech_antibot.providers.base import ProviderUnavailableError
from abitech_antibot.result import VerificationResult

_MAX_RESPONSE_BYTES = 64 * 1024


class SiteVerifyProvider:
    def __init__(self, url: str) -> None:
        self.url = url

    def verify(
        self, token: str, *, secret: str, ip: str | None, timeout: float
    ) -> VerificationResult:
        fields = {"secret": secret, "response": token}
        if ip:
            fields["remoteip"] = ip
        data = self._post(fields, timeout)
        errors = data.get("error-codes", [])
        score = data.get("score")
        metadata = data.get("metadata")
        return VerificationResult(
            success=data.get("success") is True,
            errors=tuple(str(error) for error in errors) if isinstance(errors, list) else (),
            hostname=_text(data.get("hostname")),
            action=_text(data.get("action")),
            score=float(score) if isinstance(score, (int, float)) else None,
            testing=isinstance(metadata, dict) and metadata.get("result_with_testing_key") is True,
        )

    def _post(self, fields: dict[str, str], timeout: float) -> dict[str, object]:
        request = Request(  # noqa: S310 - la URL es una constante https del paquete.
            self.url,
            data=urlencode(fields).encode(),
            headers={"Content-Type": "application/x-www-form-urlencoded"},
            method="POST",
        )
        try:
            with urlopen(request, timeout=timeout) as response:  # noqa: S310
                body = response.read(_MAX_RESPONSE_BYTES)
            data = json.loads(body)
        except (URLError, TimeoutError, ValueError) as error:
            raise ProviderUnavailableError(str(error)) from error
        if not isinstance(data, dict):
            raise ProviderUnavailableError("La respuesta no es un objeto JSON.")
        return data


def _text(value: object) -> str | None:
    return value if isinstance(value, str) else None
