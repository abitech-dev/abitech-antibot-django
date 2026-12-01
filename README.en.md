<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/imagenes/logo-oscuro.svg">
    <img alt="AntiBot for Django" src="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/imagenes/logo-claro.svg" height="80">
  </picture>
</p>

<h1 align="center">AntiBot Django</h1>

<p align="center">Protects Django forms from bots with Turnstile or reCAPTCHA by validating the token on the server</p>

<p align="center">
  <a href="https://pypi.org/project/abitechdev-antibot-django/"><img alt="PyPI version" src="https://img.shields.io/pypi/v/abitechdev-antibot-django?style=flat&color=1c6ccc&label=pypi"></a>
  <a href="https://github.com/abitech-dev/abitech-antibot-django/actions/workflows/ci.yml"><img alt="Continuous integration" src="https://img.shields.io/github/actions/workflow/status/abitech-dev/abitech-antibot-django/ci.yml?branch=main&style=flat&label=continuous%20integration"></a>
  <img alt="Django 4.2 to 6.0" src="https://img.shields.io/badge/django-4.2%20to%206.0-0c4b33?style=flat&logo=django&logoColor=white">
  <a href="https://github.com/abitech-dev/abitech-antibot-django/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-2ea043?style=flat"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp;|&nbsp;
  <a href="#usage">Usage</a> &nbsp;|&nbsp;
  <a href="#documentation">Documentation</a> &nbsp;|&nbsp;
  <a href="https://github.com/abitech-dev/abitech-antibot-django/blob/main/README.md">Español</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/diagramas/flujo-dark.svg">
  <img alt="The form sends the token, AntiBot verifies it with the provider and the request reaches the view or is rejected with a validation error" src="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/diagramas/flujo.svg">
</picture>

Public forms, such as sign-up, login or contact, receive bot submissions.
AntiBot validates the Cloudflare Turnstile or Google reCAPTCHA token on the
server, and switching providers means changing one `settings` key.

## What it does

<table>
  <tr>
    <td width="50%" valign="top">
      <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/proveedores-dark.svg"><img alt="Providers" src="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/proveedores.svg" width="28"></picture><br><strong>One field, three providers</strong><br>Turnstile, reCAPTCHA v2 and v3 are validated the same way, with <code>AntiBotField</code>.
    </td>
    <td width="50%" valign="top">
      <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/formas-dark.svg"><img alt="Ways to use it" src="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/formas.svg" width="28"></picture><br><strong>DRF, forms or code</strong><br>A field for Django REST Framework, another for forms, and <code>verify()</code>.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/politica-dark.svg"><img alt="Hostname and action" src="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/politica.svg" width="28"></picture><br><strong>Hostname, action and score</strong><br>Rejects tokens solved on another site, with another action or a low score.
    </td>
    <td width="50%" valign="top">
      <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/seguro-dark.svg"><img alt="Secure by default" src="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/seguro.svg" width="28"></picture><br><strong>Fails closed</strong><br>If the provider does not answer the token is rejected, and it will not start disabled in production.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/pruebas-dark.svg"><img alt="Tests" src="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/pruebas.svg" width="28"></picture><br><strong>Easy to test</strong><br><code>fake_verification()</code> answers in tests without calling the provider.
    </td>
    <td width="50%" valign="top">
      <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/versiones-dark.svg"><img alt="Versions" src="https://raw.githubusercontent.com/abitech-dev/abitech-antibot-django/main/docs/iconos/versiones.svg" width="28"></picture><br><strong>Django 4.2 to 6.0</strong><br>No dependencies, typed, and tested on every Django it supports.
    </td>
  </tr>
</table>

## Quick start

```bash
pip install "abitechdev-antibot-django[drf]"
```

```python
INSTALLED_APPS = [..., "abitech_antibot"]

ANTIBOT = {
    "PROVIDER": "turnstile",
    "SECRET": os.environ["TURNSTILE_SECRET"],
    "HOSTNAMES": ["app.ejemplo.pe"],
}
```

```python
from abitech_antibot.drf import AntiBotField


class RegistroSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["cf-turnstile-response"] = AntiBotField(action="registro")
```

If the token is not valid, the serializer returns the error on its field like
any other validation.

## Usage

| Provider | `PROVIDER` | Checks |
| --- | --- | --- |
| Cloudflare Turnstile | `turnstile` | Token, hostname and action |
| reCAPTCHA v2 | `recaptcha_v2` | Token and hostname |
| reCAPTCHA v3 | `recaptcha_v3` | Token, hostname, action and score |

In a Django form, the field from `abitech_antibot.forms` works the same way.
`verify()` lets the code decide:

```python
from abitech_antibot import verify

result = verify(token, ip=request.META.get("REMOTE_ADDR"), action="login")
```

## Compatibility

| Django | Python |
| --- | --- |
| 6.0 | 3.12 to 3.14 |
| 5.2 | 3.10 to 3.14 |
| 4.2 | 3.10 to 3.12 |

## Documentation

| I want to… | Document (Spanish) |
| --- | --- |
| See every key and startup check | [configuracion.md](https://github.com/abitech-dev/abitech-antibot-django/blob/main/docs/configuracion.md) |
| Protect a serializer, a form or a view | [uso.md](https://github.com/abitech-dev/abitech-antibot-django/blob/main/docs/uso.md) |
| Test my project without calling the provider | [pruebas.md](https://github.com/abitech-dev/abitech-antibot-django/blob/main/docs/pruebas.md) |
| Know why it is released this way | [ADR 0001](https://github.com/abitech-dev/abitech-antibot-django/blob/main/docs/decisiones/0001-ramas-y-publicacion.md) |
| See changes by version | [CHANGELOG.md](https://github.com/abitech-dev/abitech-antibot-django/blob/main/CHANGELOG.md) |

## Contributing

The steps and what continuous integration checks are in
[CONTRIBUTING.md](https://github.com/abitech-dev/abitech-antibot-django/blob/main/CONTRIBUTING.md). To report a vulnerability, follow
[SECURITY.md](https://github.com/abitech-dev/abitech-antibot-django/blob/main/SECURITY.md).

## License

Copyright © 2026 ABItech Perú. MIT license, see [LICENSE](https://github.com/abitech-dev/abitech-antibot-django/blob/main/LICENSE).
