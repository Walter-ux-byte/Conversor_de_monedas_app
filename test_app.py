from app import app, celsius_a_fahrenheit, celsius_a_kelvin

def test_celsius_a_fahrenheit():
    assert celsius_a_fahrenheit(0) == 32.0
    assert celsius_a_fahrenheit(100) == 212.0

def test_celsius_a_kelvin():
    assert celsius_a_kelvin(0) == 273.15
    assert celsius_a_kelvin(25) == 298.15

def test_web_conversor():
    cliente = app.test_client()
    respuesta = cliente.post("/", data={"celsius": "100", "unidad": "fahrenheit"})
    assert respuesta.status_code == 200
    assert b"212.0" in respuesta.data
