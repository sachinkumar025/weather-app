import requests

API_KEY = "8c8561e71297f5ee83f1adcb3ff05003"  
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code == 200:
        weather = data["weather"][0]["description"]
        temperature = data["main"]["temp"]
        print(f"🌦️ Weather in {city_name}: {weather}")
        print(f"🌡️ Temperature: {temperature}°C")
    else:
        print("❌ Error:", data.get("message", "Unable to fetch weather"))

if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)
