
import requests

API_KEY = "PASTE_YOUR_NEW_API_KEY_HERE"

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 404:
            print("City not found!")
            return

        if response.status_code == 401:
            print("Invalid API key. Check your key.")
            return

        response.raise_for_status()
        data = response.json()

        print("\n====== WEATHER REPORT ======")
        print("City:", data.get("name"))
        print("Temperature:", data["main"].get("temp"), "°C")
        print("Humidity:", data["main"].get("humidity"), "%")
        print("Weather:", data["weather"][0].get("description"))
        print("Wind Speed:", data["wind"].get("speed"), "m/s")
        print("============================\n")

    except requests.exceptions.RequestException:
        print("Network error. Check your internet connection.")

print("WELCOME TO WEATHER APP")

while True:
    city = input("\nEnter city name (blank to exit): ").strip()

    if not city:
        print("Thank you for using Weather App!")
        break

    get_weather(city)
        