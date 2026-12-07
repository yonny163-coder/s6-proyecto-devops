
from flask import Flask, jsonify

app = Flask(__name__)

# Catálogo simulado de documentos administrativos
documentos = [
    {
        "id": 1,
        "nombre": "Reglamento interno",
        "categoria": "Administración",
        "descripcion": "Normas y procedimientos internos de la organización."
    },
    {
        "id": 2,
        "nombre": "Protocolo de contratación",
        "categoria": "Personal",
        "descripcion": "Procedimiento para la incorporación de nuevos funcionarios."
    },
    {
        "id": 3,
        "nombre": "Presupuesto anual",
        "categoria": "Finanzas",
        "descripcion": "Registro simulado de planificación presupuestaria."
    },
    {
        "id": 4,
        "nombre": "Manual de procedimientos",
        "categoria": "Administración",
        "descripcion": "Orientaciones para realizar tareas administrativas."
    },
    {
        "id": 5,
        "nombre": "Registro de asistencia",
        "categoria": "Personal",
        "descripcion": "Modelo de control de asistencia del personal."
    }
]


# Endpoint para comprobar el estado de la API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "estado": "activo",
        "servicio": "DocuGestion API"
    }), 200


# Endpoint para consultar el catálogo de documentos
@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    return jsonify(documentos), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
