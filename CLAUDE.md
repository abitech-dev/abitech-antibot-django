# CLAUDE.md

## 1. Proyecto

**abitechdev-antibot-django.** Paquete PyPI que protege los formularios
de Django contra bots con Cloudflare Turnstile o Google reCAPTCHA v2 y
v3. Valida el token en el servidor con `verify()`, un campo de Django
REST Framework o un campo de formulario de Django.

- Genérico de Abitech y público en PyPI, con licencia MIT. Hermano de
  `abitechdev/antibot-laravel` (Composer) y `@abitechdev/antibot` (npm),
  con los mismos proveedores, campo `cf-turnstile-response` y mensajes.
- Soporta Python 3.10 o superior y Django 4.2 a 6.0.
- Idioma (excepción de `core/04` regla 3). Módulos, clases, funciones y
  variables en inglés; mensajes, docs y commits en español.

## 2. Comandos

```bash
uv sync
uv run pytest
uv run ruff check && uv run ruff format --check
uv run mypy
uv build                     # dist/ con el .whl y el .tar.gz
uvx pip-audit
```

## 3. Puertas de calidad

La CI (`.github/workflows/ci.yml`) corre en cada PR y en cada push a
`main`: ruff, mypy, pytest en la matriz de Python y Django prometida,
`pip-audit`, gitleaks y la revisión de que el `.whl` no lleve pruebas,
`docs/` ni `.claude/`. Antes de entregar, todas sin errores.

## 4. Lo que sorprende

1. **Sin dependencias.** La llamada al proveedor usa `urllib.request`;
   Django REST Framework es un extra (`abitechdev-antibot-django[drf]`).
2. **No se apaga en producción.** `ENABLED=False` con `DEBUG=False`
   impide arrancar; en local se usan las claves de prueba de Cloudflare.
3. **Fallo cerrado.** Si el proveedor no responde, el token no pasa, con
   un error propio y distinto del token inválido.

## 5. Configuración de Claude Code

Dónde va cada pieza, `core/06`; cómo se escribe, `core/08`. Proyecto en
**modo compartido**. `CLAUDE.md` y `.claude/` se versionan aquí, y su
versión vive en el repositorio privado `abitech-dev/_claude`, con el
perfil `django-package` en su `claude-sync.json`.

- `rules/core/`, `agents/`, `hooks/*.py` y las skills son copia de la base
  global. Se editan en `~/.claude` y llegan con `sync.py guardar global` y
  luego `sync.py restaurar abitech-antibot-django`.
- Una buena práctica que convenga fijar se propone como cambio en su
  regla; nunca se aplica en silencio.

## 6. Despliegue

Un paquete no se despliega; se publica según `tech/python-package.md`
regla 4 y el ADR 0001. Al unir a `main` el PR que fecha la versión,
`release.yml` crea la etiqueta y publica en PyPI con *trusted
publishing*. El push pide confirmación (`settings.json`).
