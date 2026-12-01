# Changelog

Cambios notables de abitechdev-antibot-django, según Keep a Changelog 1.1 y
SemVer 2.0.

## [Sin publicar]

## [0.1.2] - 2026-12-01

### Corregido

- Las claves de prueba de Cloudflare pasan aunque se exija una acción o un dominio.

## [0.1.1] - 2026-12-01

### Corregido

- Las imágenes y los enlaces del README se ven en PyPI.

## [0.1.0] - 2026-12-01

### Añadido

- `verify()` comprueba el token de Cloudflare Turnstile, reCAPTCHA v2 o v3.
- Campo para formularios de Django y campo para Django REST Framework.
- Rechazo del token resuelto en otro dominio (`HOSTNAMES`), con otra
  acción o con puntaje bajo en reCAPTCHA v3.
- Error propio cuando el proveedor no responde, sin dejar pasar el token.
- `manage.py check` falla si la verificación queda apagada en producción.
- `fake_verification()` para las pruebas del proyecto, sin llamar al
  proveedor.

[Sin publicar]: https://github.com/abitech-dev/abitech-antibot-django/compare/v0.1.2...HEAD
[0.1.2]: https://github.com/abitech-dev/abitech-antibot-django/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/abitech-dev/abitech-antibot-django/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/abitech-dev/abitech-antibot-django/releases/tag/v0.1.0
