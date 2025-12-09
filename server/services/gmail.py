from __future__ import print_function
import os.path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Solo lectura de correos (seguro)
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def _get_gmail_service():
    """
    Crea o reutiliza las credenciales para acceder a la API de Gmail.
    Usa credentials.json (descargado de Google Cloud)
    y genera token.json la primera vez que te autenticas.
    """
    creds = None

    # token.json guarda el acceso después del primer login
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    # Si no hay creds o están vencidas, renovamos / pedimos login
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # credentials.json debe estar en la carpeta "server/"
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Guardamos para la próxima vez
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    service = build("gmail", "v1", credentials=creds)
    return service


def resumen_correos(usuario_id: str = "default") -> str:
    """
    Devuelve un resumen de los últimos correos recibidos en la bandeja de entrada.
    """
    try:
        service = _get_gmail_service()

        # Obtenemos últimos 5 mensajes de la bandeja de entrada
        results = (
            service.users()
            .messages()
            .list(userId="me", labelIds=["INBOX"], maxResults=5)
            .execute()
        )
        messages = results.get("messages", [])

        if not messages:
            return "No encontré correos recientes en tu bandeja de entrada 📭."

        resumenes = []

        for msg in messages:
            m = (
                service.users()
                .messages()
                .get(
                    userId="me",
                    id=msg["id"],
                    format="metadata",
                    metadataHeaders=["From", "Subject"],
                )
                .execute()
            )

            headers = {h["name"]: h["value"] for h in m["payload"]["headers"]}
            de = headers.get("From", "Remitente desconocido")
            asunto = headers.get("Subject", "(Sin asunto)")

            resumenes.append(f"- {asunto} — de {de}")

        texto = "Estos son tus últimos correos en Gmail:\n" + "\n".join(resumenes)
        return texto

    except Exception as e:
        return f"Tuve un problema al leer tus correos de Gmail: {e}"
