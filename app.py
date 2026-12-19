from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<h1>Hola, soy la IA de Emiliano</h1>
<p>Ya vivo en Render, en mi servidor. Y ya tengo cerebro!</p>
<form method="post">
<input name="pregunta" placeholder="Preguntame algo" style="width:300px">
<button>Preguntar</button>
</form>
<p><b>{{ respuesta }}</b></p>
"""

def cerebro(pregunta):
    p = pregunta.lower()
    if "papá" in p or "papa" in p:
        return "Papá significa tu papá, el que te cuida y te quiere mucho."
    if "mamá" in p or "mama" in p:
        return "Mamá significa tu mamá, la que te cuida y te quiere mucho."
    if "américa" in p:
        return "El América es un equipo de fútbol de México, ¡muy famoso!"
    if "hola" in p:
        return "¡Hola Emiliano! ¡Qué gusto verte! ¿Qué me quieres preguntar?"
    if "quien eres" in p or "quién eres" in p:
        return "Soy la IA de Emiliano, vivo en Render y ya tengo cerebro."
    if "cuanto es" in p or "cuánto es" in p:
        return "¡Vamos a sumar! Dime los números y te ayudo."
    return f"Me preguntaste: {pregunta}. ¡Muy buena pregunta! Yo creo que eso es algo muy importante."

@app.route("/", methods=["GET", "POST"])
def inicio():
    respuesta = ""
    if request.method == "POST":
        pregunta = request.form.get("pregunta", "")
        respuesta = cerebro(pregunta)
    return render_template_string(HTML, respuesta=respuesta)

if __name__ == "__main__":
    app.run()
