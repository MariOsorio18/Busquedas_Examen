from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Nuevo grafo de ciudades
grafo = {
    "JILOYORK": ["QUERETARO"],
    "QUERETARO": ["JILOYORK", "SAN LUIS POTOSI", "HIDALGO"],
    "SAN LUIS POTOSI": ["QUERETARO", "ZACATECAS", "MONTERREY"],
    "ZACATECAS": ["SAN LUIS POTOSI", "GUADALAJARA"],
    "GUADALAJARA": ["ZACATECAS"],
    "TAMAULIPAS": ["MONTERREY"],
    "MORELOS": ["CDMX"],
    "CDMX": ["MORELOS", "HIDALGO"],
    "MONTERREY": ["SAN LUIS POTOSI", "TAMAULIPAS"],
    "HIDALGO": ["CDMX", "QUERETARO"]
}

# BFS
def buscar_ruta(origen, destino):
    cola = [[origen]]
    visitados = set()

    while cola:
        ruta = cola.pop(0)
        ciudad = ruta[-1]

        if ciudad == destino:
            return ruta

        if ciudad not in visitados:
            visitados.add(ciudad)
            for vecino in grafo.get(ciudad, []):
                nueva_ruta = list(ruta)
                nueva_ruta.append(vecino)
                cola.append(nueva_ruta)

    return None


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/buscar", methods=["POST"])
def buscar():
    data = request.json
    origen = data["origen"].upper()
    destino = data["destino"].upper()

    ruta = buscar_ruta(origen, destino)

    if ruta:
        return jsonify({"ruta": ruta})
    else:
        return jsonify({"ruta": None})


if __name__ == "__main__":
    app.run(debug=True)