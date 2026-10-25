from flask import Flask, jsonify

app = Flask(__name__)

# Datos completamente ficticios. No usar datos reales de pacientes.
APPOINTMENTS = [
    {"id": 1, "patient": "Paciente Demo A", "date": "2026-11-02", "status": "scheduled"},
    {"id": 2, "patient": "Paciente Demo B", "date": "2026-11-03", "status": "confirmed"},
]

@app.get("/")
def health():
    return jsonify({"service": "meditrack-training-api", "status": "ok"})

@app.get("/appointments")
def appointments():
    return jsonify(APPOINTMENTS)

@app.get("/appointments/<int:appointment_id>")
def appointment_by_id(appointment_id: int):
    result = next((a for a in APPOINTMENTS if a["id"] == appointment_id), None)
    if result is None:
        return jsonify({"error": "appointment_not_found"}), 404
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
