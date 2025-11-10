from flask import Flask, request, jsonify
from models import Employee, PayrollInput
from payroll import calcular_nomina

app = Flask(__name__)

# --- Base de datos simulada ---
EMP = {
    1: Employee(id=1, nombre="Rafael Arenas", categoria="Docente", antiguedad_anhos=10),
    2: Employee(id=2, nombre="Lucía Pérez", categoria="Administrativo", antiguedad_anhos=3),
}

@app.get("/ping")
def ping():
    """Ruta de prueba: sirve para comprobar que el servidor funciona"""
    return {"status": "ok"}

@app.get("/empleados")
def listar_empleados():
    """Devuelve la lista de empleados registrados"""
    return jsonify([e.model_dump() for e in EMP.values()])

@app.post("/nomina")
def nomina():
    """Calcula la nómina a partir de los datos enviados en JSON"""
    data = request.get_json(force=True)
    p = PayrollInput(**data)
    res = calcular_nomina(p)
    return jsonify(res.model_dump())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
