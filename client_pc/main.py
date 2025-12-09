import requests
from core.voz import escuchar, hablar
from core.comandos import ejecutar_comando_local

API_URL = "http://127.0.0.1:8000/jarvis/comando"

def main():
    hablar("Hola Javi, ya estoy conectada al servidor. ¿Qué necesitas?")

    while True:
        texto = escuchar()

        if not texto:
            continue

        # 1) Revisar si es comando LOCAL
        respuesta_local = ejecutar_comando_local(texto)

        if respuesta_local:
            hablar(respuesta_local)
            continue  # no consultar al servidor

        # 2) Si no es local → enviar al servidor
        payload = {"texto": texto, "usuario_id": "javi"}

        try:
            resp = requests.post(API_URL, json=payload)
            data = resp.json()
            respuesta = data.get("respuesta", "No entendí muy bien eso, Javi.")
        except Exception as e:
            respuesta = f"No pude conectar al servidor: {e}"

        hablar(respuesta)

if __name__ == "__main__":
    main()
