"""Protege los formularios de Django contra bots con Turnstile o reCAPTCHA."""

from importlib.metadata import version

from abitech_antibot.result import VerificationResult
from abitech_antibot.verification import verify

__version__ = version("abitechdev-antibot-django")

__all__ = ["VerificationResult", "__version__", "verify"]
