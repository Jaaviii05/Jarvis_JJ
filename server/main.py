from fastapi import FastAPI
from pydantic import BaseModel
from services import clima, calendario, gmail, emociones, memoria
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Jarvis API Central", version="1.0.0")

# Habilitar CORS para permitir que el panel web se conecte
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite TODOS los orígenes (luego lo hacemos más seguro)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ComandoRequest(BaseModel):
    texto: str
    usuario_id: str | None = None

class RespuestaJarvis(BaseModel):
    respuesta: str


@app.get("/")
def raiz():
    return {"status": "ok", "mensaje": "Jarvis API funcionando correctamente 🚀"}


@app.post("/jarvis/comando", response_model=RespuestaJarvis)
def procesar_comando(data: ComandoRequest):
    texto = data.texto.lower()

    # Ruteo básico por palabras clave
    if "clima" in texto:
        resp = clima.obtener_clima_actual("Santiago, Chile")

    elif "agenda" in texto or "reunión" in texto:
        resp = calendario.resumen_agenda(usuario_id=data.usuario_id)

    elif "correo" in texto or "gmail" in texto:
        resp = gmail.resumen_correos(usuario_id=data.usuario_id)

    elif "cómo estás" in texto or "como estas" in texto:
        resp = emociones.estado_actual()
    elif "recuerda" in texto:
        # Ej: "recuerda que mañana tengo reunión"
        info = texto.replace("recuerda", "").strip()
        resp = memoria.guardar_recuerdo(info)

    elif "qué recuerdas" in texto or "que recuerdas" in texto or "mis recuerdos" in texto:
        resp = memoria.obtener_memoria()

    else:
        resp = emociones.responder_como_amiga(texto, usuario_id=data.usuario_id)

    return RespuestaJarvis(respuesta=resp)

