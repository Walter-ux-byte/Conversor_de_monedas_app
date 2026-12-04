from flask import Flask, request, render_template_string

app = Flask(__name__)

def celsius_a_fahrenheit(c):
    return round((c * 9 / 5) + 32, 2)

def celsius_a_kelvin(c):
    return round(c + 273.15, 2)

HTML = """
<!DOCTYPE html>
<html>
<head><title>Conversor Web</title></head>
<body style="font-family: Arial; text-align: center; margin-top: 50px;">
    <h2>Conversor de Temperatura Web</h2>
    <form method="POST">
        <input type="number" step="any" name="celsius" placeholder="Grados Celsius" required>
        <select name="unidad">
            <option value="fahrenheit">A Fahrenheit (°F)</option>
            <option value="kelvin">A Kelvin (K)</option>
        </select>
        <button type="submit">Convertir</button>
    </form>
    {% if resultado is not none %}
        <h3>Resultado: {{ resultado }}</h3>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    if request.method == "POST":
        c = float(request.form["celsius"])
        unidad = request.form["unidad"]
        if unidad == "fahrenheit":
            resultado = f"{celsius_a_fahrenheit(c)} °F"
        elif unidad == "kelvin":
            resultado = f"{celsius_a_kelvin(c)} K"
    return render_template_string(HTML, resultado=resultado)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
