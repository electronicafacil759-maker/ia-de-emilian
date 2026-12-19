import os
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <h1>Hola, soy la IA de Emiliano</h1>
    <p>Ya vivo en Render, en mi servidor.</p>
    <input id="p" placeholder="Escribeme algo">
    <button onclick="preguntar()">Preguntar</button>
    <p id="r"></p>
    <script>
    async function preguntar() {
        let pregunta = document.getElementById('p').value;
        let res = await fetch('/preguntar', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({pregunta: pregunta})
        });
        let data = await res.json();
        document.getElementById('r').innerText = data.respuesta;
    }
    </script>
    """

@app.route("/preguntar", methods=["POST"])
def preguntar():
    pregunta = request.json.get("pregunta", "")
    # Por ahora contesta simple. En el siguiente paso le conectamos el cerebro gratis de Groq.
    return jsonify({"respuesta": "Me dijiste: " + pregunta + ". Ya estoy viva en mi servidor, ahora falta conectarme el cerebro para contestarte bien."})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)