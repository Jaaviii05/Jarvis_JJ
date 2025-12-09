import os
import webbrowser
import subprocess
import pyautogui

#definir comandos locales
def ejecutar_comando_local(texto):
    t = texto.lower()

    # ====== ABRIR APPS ======

    if "abre youtube" in t:
        webbrowser.open("https://youtube.com")
        return "Abriendo YouTube..."

    if "abre google" in t or "abre chrome" in t:
        webbrowser.open("https://google.com")
        return "Abriendo Google..."

    if "abre spotify" in t:
        # Si tienes Spotify instalado:
        try:
            os.startfile("spotify")
            return "Abriendo Spotify..."
        except:
            return "No pude abrir Spotify."

    if "abre whatsapp" in t:
        webbrowser.open("https://web.whatsapp.com")
        return "Abriendo WhatsApp Web..."

    if "abre visual studio code" in t or "abre vscode" in t:
        try:
            subprocess.Popen(["code"])
            return "Abriendo Visual Studio Code..."
        except:
            return "No pude abrir VSCode."

    # ====== CONTROL DE VOLUMEN ======

    if "sube el volumen" in t or "súbeme el volumen" in t:
        pyautogui.press('volumeup')
        return "Subiendo volumen."

    if "baja el volumen" in t:
        pyautogui.press('volumedown')
        return "Bajando volumen."

    if "mute" in t or "silencia" in t:
        pyautogui.press('volumemute')
        return "Silenciando."

    # ====== SISTEMA ======

    if "apaga el pc" in t or "apaga el computador" in t:
        os.system("shutdown /s /t 5")
        return "Apagando el PC en 5 segundos..."

    # Si ninguna coincidió:
    return None
