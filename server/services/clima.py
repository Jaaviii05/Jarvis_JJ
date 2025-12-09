import requests

API_KEY = "cce0389a2a3555eefd68914d82f32c54"  # Tu API Key real

def obtener_clima_actual(ciudad: str):
    """Consulta clima real usando OpenWeather API."""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

    try:
        resp = requests.get(url)
        data = resp.json()

        if resp.status_code != 200:
            return f"No pude obtener el clima real: {data.get('message', 'error desconocido')}"

        descripcion = data["weather"][0]["description"].capitalize()
        temp = data["main"]["temp"]
        humedad = data["main"]["humidity"]
        sensacion = data["main"]["feels_like"]

        return (
            f"En {ciudad} hay {temp}°C, {descripcion}, humedad {humedad}% "
            f"y sensación térmica de {sensacion}°C. 🌡️"
        )

    except Exception as e:
        return f"Ocurrió un error al consultar el clima real: {e}"
