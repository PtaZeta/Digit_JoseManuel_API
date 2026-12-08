from flask import Flask, jsonify

app = Flask(__name__)

CLASES = [
    {"id": 1, "dia": "Lunes", "hora": "18:00", "actividad": "Spinning", "plazas": 12},
    {"id": 2, "dia": "Miércoles", "hora": "19:00", "actividad": "Yoga", "plazas": 8},
    {"id": 3, "dia": "Viernes", "hora": "17:30", "actividad": "Funcional", "plazas": 10},
]

@app.after_request
def cors(resp):
    resp.headers["Access-Control-Allow-Origin"] = "*"
    return resp

@app.route("/")
def inicio():
    return jsonify({"mensaje": "API Python del Gimnasio Tierra", "version": 1})

@app.route("/api/clases")
def clases():
    return jsonify(CLASES)
