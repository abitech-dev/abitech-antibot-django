# Changelog

Cambios notables de abitechdev-antibot-django, según Keep a Changelog 1.1 y
SemVer 2.0.

## [Sin publicar]

### Añadido

- `verify()` comprueba el token de Cloudflare Turnstile, reCAPTCHA v2 o v3.
- Campo para formularios de Django y campo para Django REST Framework.
- Rechazo del token resuelto en otro dominio (`HOSTNAMES`), con otra
  acción o con puntaje bajo en reCAPTCHA v3.
- Error propio cuando el proveedor no responde, sin dejar pasar el token.
- `manage.py check` falla si la verificación queda apagada en producción.
- `fake_verification()` para las pruebas del proyecto, sin llamar al
  proveedor.
