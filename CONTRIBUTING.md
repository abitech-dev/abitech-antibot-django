# Contribuir

Gracias por querer mejorar el paquete. Esta guía resume lo que revisa la
integración continua, para que tu PR pase a la primera.

## Preparar el entorno

Hace falta [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/abitech-dev/abitech-antibot-django.git
cd abitech-antibot-django
uv sync
uv run pytest
```

## Antes de abrir el PR

- Cada cambio de comportamiento lleva su prueba en `tests/`.
- `uv run ruff check`, `uv run ruff format --check` y `uv run mypy` pasan
  sin errores.
- El código sigue funcionando en Python 3.10 y Django 4.2, porque el
  paquete lo promete.
- Ninguna dependencia nueva sin necesidad: la llamada al proveedor usa la
  biblioteca estándar.

## Mensajes de commit

Se usan [Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/),
como `feat(drf): aceptar hCaptcha` o `fix(verify): leer la IP detrás de un proxy`.

Cada cambio que nota quien usa el paquete suma su línea en la sección
`[Sin publicar]` del `CHANGELOG.md`, en el mismo PR.

## Publicación

Las versiones siguen [SemVer](https://semver.org/lang/es/). Un `fix` sube el
parche, un `feat` la menor y un cambio incompatible la mayor.

1. Un PR cambia `## [Sin publicar]` por la versión con su fecha, por ejemplo
   `## [0.2.0] - 2026-12-15`, deja arriba una sección `[Sin publicar]` vacía
   y sube `version` en `pyproject.toml`.
2. Al unirlo, la Action publica en PyPI con *trusted publishing*, crea la
   etiqueta `v0.2.0` y el release de GitHub con esas notas.
