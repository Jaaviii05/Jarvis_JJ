frases_amiga = [
    "Ay Javi, mira… tú puedes con todo, ¿ya? 💪",
    "Respira un poquito, estoy aquí contigo.",
    "Qué heavy lo que me dices, cuéntame más.",
    "A veces la vida friega, pero tú eres más brígida que ella 😎"
]

def estado_actual():
    return "Estoy bien, Javi. Aquí contigo, como siempre 🤍"

def responder_como_amiga(texto: str, usuario_id: str = None):
    # Luego esto lo reemplazamos por GPT conectado
    import random
    return random.choice(frases_amiga)
