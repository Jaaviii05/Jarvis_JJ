from google.cloud import firestore
from datetime import datetime
import os

# Apunta al archivo de credenciales dentro de /server
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "firestore-key.json"

db = firestore.Client()
coleccion = db.collection("memoria_jarvis")

def guardar_recuerdo(texto: str):
    """Guarda un recuerdo en Firestore."""
    doc = {
        "texto": texto,
        "fecha": datetime.now()
    }
    coleccion.add(doc)
    return "Listo Javi, ya lo guardé en mi memoria 💛"


def obtener_memoria():
    """Obtiene los últimos 10 recuerdos guardados."""
    docs = (
        coleccion.order_by("fecha", direction=firestore.Query.DESCENDING)
        .limit(10)
        .stream()
    )

    recuerdos = [d.to_dict() for d in docs]

    if not recuerdos:
        return "Aún no tengo recuerdos guardados contigo 😢"

    texto = "Aquí están tus recuerdos más recientes:\n"
    for r in recuerdos:
        fecha = r["fecha"].strftime("%Y-%m-%d %H:%M")
        texto += f"- ({fecha}) {r['texto']}\n"

    return texto
