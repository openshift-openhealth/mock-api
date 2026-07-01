from flask import Flask, jsonify, request

app = Flask(__name__)

PACIENTES = [
    {"id": 1, "nombre": "Juan Perez", "dni": "12345678"},
    {"id": 2, "nombre": "Maria Lopez", "dni": "87654321"},
]

TURNOS = [
    {"id": 1, "fecha": "2026-07-01", "hora": "10:00", "paciente_id": 1},
    {"id": 2, "fecha": "2026-07-01", "hora": "11:00", "paciente_id": 2},
]


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/api/pacientes", methods=["GET"])
def pacientes():
    return jsonify({"data": PACIENTES, "total": len(PACIENTES)})


@app.route("/api/pacientes/<int:paciente_id>", methods=["GET"])
def paciente(paciente_id):
    p = next((p for p in PACIENTES if p["id"] == paciente_id), None)
    if not p:
        return jsonify({"error": "not found"}), 404
    return jsonify(p)


@app.route("/api/turnos", methods=["GET", "POST"])
def turnos():
    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        nuevo = {"id": len(TURNOS) + 1, **data}
        TURNOS.append(nuevo)
        return jsonify({"status": "created", "data": nuevo}), 201
    return jsonify({"data": TURNOS, "total": len(TURNOS)})


@app.route("/debug/headers")
def debug_headers():
    headers = {k: v for k, v in request.headers}
    return jsonify({
        "remote_addr": request.remote_addr,
        "headers": headers,
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
