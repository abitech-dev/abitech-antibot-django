# Probar el proyecto que usa el paquete

Cómo escribir las pruebas de un formulario protegido sin llamar al
proveedor ni apagar el paquete.

## Con el doble

`fake_verification()` hace que `verify()` y los dos campos respondan lo que
se le pide. Sirve como `with` y como decorador.

```python
from abitech_antibot.testing import fake_verification


@fake_verification()
def test_registra_la_cuenta(client):
    respuesta = client.post("/registro", {"email": "ana@ejemplo.pe", "cf-turnstile-response": "x"})
    assert respuesta.status_code == 201


def test_rechaza_un_bot(client):
    with fake_verification(success=False, errors=("invalid-input-response",)):
        respuesta = client.post(
            "/registro", {"email": "ana@ejemplo.pe", "cf-turnstile-response": "x"}
        )
    assert respuesta.status_code == 400
```

## Por qué no apagarlo

`ENABLED=False` solo se admite con `DEBUG=True`, y el ejecutor de pruebas
de Django corre con `DEBUG=False`. El doble prueba el camino real del
formulario, incluido el rechazo, que con el paquete apagado nunca se ve.
