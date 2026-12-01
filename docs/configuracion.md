# Configuración

Referencia de `settings.ANTIBOT`, para quien instala el paquete en su
proyecto Django.

## Claves

| Clave | Por defecto | Qué hace |
| --- | --- | --- |
| `PROVIDER` | `"turnstile"` | `turnstile`, `recaptcha_v2` o `recaptcha_v3` |
| `SECRET` | `""` | Clave secreta del proveedor. Obligatoria si está encendido |
| `ENABLED` | `True` | `False` solo con `DEBUG=True`; en producción no arranca |
| `TIMEOUT` | `5` | Segundos de espera al proveedor |
| `HOSTNAMES` | `()` | Dominios donde se acepta el desafío; vacío no comprueba |
| `MIN_SCORE` | `0.5` | Puntaje mínimo de reCAPTCHA v3, de `0.0` a `1.0` |

El paquete no lee el entorno: el proyecto pasa los valores desde sus
`settings`.

```python
INSTALLED_APPS = [..., "abitech_antibot"]

ANTIBOT = {
    "PROVIDER": "turnstile",
    "SECRET": os.environ["TURNSTILE_SECRET"],
    "HOSTNAMES": ["app.ejemplo.pe"],
}
```

## Comprobaciones de arranque

`manage.py check` las corre, y `verify()` se niega a responder mientras
falle alguna.

| Código | Problema |
| --- | --- |
| `abitech_antibot.E001` | Una clave que el paquete no conoce, casi siempre mal escrita |
| `abitech_antibot.E002` | Un proveedor que no existe |
| `abitech_antibot.E003` | `SECRET` vacío con la verificación encendida |
| `abitech_antibot.E004` | `ENABLED=False` con `DEBUG=False` |

## Claves de prueba de Cloudflare

En local conviene dejar el paquete encendido con las claves de prueba que
publica Cloudflare, que recorren el flujo completo sin bots reales.

| Clave secreta | Resultado |
| --- | --- |
| `1x0000000000000000000000000000000AA` | Siempre pasa |
| `2x0000000000000000000000000000000AA` | Siempre falla |
| `3x0000000000000000000000000000000AA` | Responde que el token ya se usó |

Con estas claves Cloudflare responde el dominio `example.com` y ninguna acción, y
marca la respuesta como de prueba. El paquete la reconoce y no compara `HOSTNAMES`
ni la acción esperada; con una clave real esa marca no llega.

Fuente: [Turnstile, *Testing*](https://developers.cloudflare.com/turnstile/troubleshooting/testing/).
