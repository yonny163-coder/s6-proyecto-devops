
import sys
from pathlib import Path

# Permite importar la aplicación desde la carpeta src
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from app import app


def test_health():
    cliente = app.test_client()

    respuesta = cliente.get("/health")

    assert respuesta.status_code == 200
    assert respuesta.json["estado"] == "activo"


def test_obtener_documentos():
    cliente = app.test_client()

    respuesta = cliente.get("/api/documentos")

    assert respuesta.status_code == 200
    assert len(respuesta.json) == 5


def test_documentos_tienen_categorias():
    cliente = app.test_client()

    respuesta = cliente.get("/api/documentos")
    documentos = respuesta.json

    categorias = ["Administración", "Personal", "Finanzas"]

    for documento in documentos:
        assert documento["categoria"] in categorias
