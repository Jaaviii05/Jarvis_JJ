# integracion de la voz con speech recognition y pyttsx3
# MIGRAR DE SPEECH_RECOGNITION A WHISPER PARA MAYOR PRIVACIDAD)

import speech_recognition as sr
import pyttsx3

r = sr.Recognizer()
tts = pyttsx3.init()

def hablar(texto):
    print("Jarvis:", texto)
    tts.say(texto)
    tts.runAndWait()

def escuchar():
    with sr.Microphone() as source:
        print("Escuchando...")
        audio = r.listen(source)

        try:
            texto = r.recognize_google(audio, language="es-CL")
            print("Tú:", texto)
            return texto
        except:
            return ""
