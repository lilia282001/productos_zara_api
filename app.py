import json
from pathlib import Path

from flask import Flask, jsonify, render_template_string, url_for

# Creación de la aplicación Flask
app = Flask(__name__)


@app.route('/')
def home():
    return render_template_string(
        """
        <!doctype html>
        <html lang="es">
        <head>
            <meta charset="utf-8">
            <meta name="viewport" content="width=device-width, initial-scale=1">
            <title>API de artículos</title>
            <style>
                body {
                    max-width: 900px;
                    margin: 3rem auto;
                    padding: 0 1rem;
                    color: #242424;
                    font: 16px/1.5 Arial, sans-serif;
                    background: #f5f6f8;
                }
                h1 { margin-bottom: 0.4rem; }
                .intro { color: #555; margin-bottom: 1.5rem; }
                table {
                    width: 100%;
                    border-collapse: collapse;
                    background: #fff;
                    border-radius: 8px;
                    overflow: hidden;
                    box-shadow: 0 2px 10px #00000012;
                }
                th, td {
                    padding: 1rem;
                    text-align: left;
                    vertical-align: top;
                    border-bottom: 1px solid #e7e7e7;
                }
                th { background: #242424; color: #fff; }
                code {
                    padding: 0.2rem 0.4rem;
                    background: #f0f0f0;
                    border-radius: 4px;
                }
                a { color: #075fc7; }
            </style>
        </head>
        <body>
            <h1>API de artículos</h1>
            <p class="intro">Índice de endpoints disponibles.</p>
            <table>
                <thead>
                    <tr>
                        <th>Método</th>
                        <th>Descripción</th>
                        <th>Ruta</th>
                        <th>Ejemplo de uso</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>GET</td>
                        <td>Muestra el índice de los endpoints disponibles de la API.</td>
                        <td><code>/</code></td>
                        <td><a href="{{ home_url }}">Abrir índice de la API</a></td>
                    </tr>
                    <tr>
                        <td>GET</td>
                        <td>Devuelve todos los artículos en formato JSON.</td>
                        <td><code>/artículos</code></td>
                        <td><a href="{{ endpoint_url }}">Consultar artículos</a></td>
                    </tr>
                </tbody>
            </table>
        </body>
        </html>
        """,
            home_url=url_for('home'),
        endpoint_url=url_for('obtener_artículos'),
    )


# Definición de la ruta (/artículos) con un método GET
@app.route('/artículos', methods=['GET'])
def obtener_artículos():
    ruta_archivo = (
        Path(__file__).resolve().parent / "data" / "datos_artículos.json"
    )
    with ruta_archivo.open(encoding="utf-8") as archivo:
        artículos = json.load(archivo)

    return jsonify(artículos)

if __name__ == '__main__':
    app.run(debug=True, port=5000)