# Uso

Cómo proteger un formulario o un endpoint, para quien ya configuró el
paquete ([configuración](configuracion.md)).

## Django REST Framework

Requiere el extra `drf` (`pip install "abitechdev-antibot-django[drf]"`).
El campo es de solo escritura y toma la IP de la petición del contexto.

```python
from abitech_antibot.drf import AntiBotField


class RegistroSerializer(serializers.Serializer):
    email = serializers.EmailField()

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["cf-turnstile-response"] = AntiBotField(action="registro")
```

El nombre `cf-turnstile-response` es el que envía el widget de Turnstile y
el componente `<abitech-antibot>`. Se declara en `__init__` porque lleva
guiones.

## Formularios de Django

```python
from abitech_antibot.forms import AntiBotField


class ContactoForm(forms.Form):
    def __init__(self, *args, request=None, **kwargs):
        super().__init__(*args, **kwargs)
        ip = request.META.get("REMOTE_ADDR") if request else None
        self.fields["cf-turnstile-response"] = AntiBotField(ip=ip)
```

## En el código

```python
from abitech_antibot import verify

resultado = verify(token, ip=request.META.get("REMOTE_ADDR"), action="login")
if not resultado.success:
    return Response({"message": resultado.message}, status=400)
```

`resultado.errors` trae los códigos del proveedor y los del paquete:

| Código | Cuándo |
| --- | --- |
| `missing-input-response` | No llegó token |
| `invalid-input-response` | Token falso o de más de 2048 caracteres |
| `timeout-or-duplicate` | Token vencido o ya usado |
| `hostname-mismatch` | Desafío resuelto en un dominio fuera de `HOSTNAMES` |
| `action-mismatch` | Otra acción que la esperada |
| `score-too-low` | Puntaje de reCAPTCHA v3 bajo `MIN_SCORE` |
| `provider-unavailable` | El proveedor no respondió; el token no pasa |

`resultado.message` es el texto para la persona. Dominio, acción y puntaje
dicen lo mismo que un token inválido, para no enseñarle al bot qué
corregir.
