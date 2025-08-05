# mini weather app by RAKIB DHALI

import requests
import os
from dotenv import load_dotenv

load_dotenv()

apiKey = os.getenv("weather_api_key")



city = input("enter the city: ")

url = f"https://api.weatherapi.com/v1/current.json?key={apiKey}&q={city}&aqi=no"

res = requests.get(url)

if res.status_code == 200:
    data = res.json()

    country = data["location"]["country"]
    location = data["location"]["name"]
    temparature = data["current"]["temp_c"]
    feel = data["current"]["feelslike_c"]
    windSpeed = data["current"]["wind_kph"]   
    humidity = data["current"]["humidity"]   
    lastUpdated = data["current"]["last_updated"]
    condition = data["current"]["condition"]["text"]

    print("Weather overview")
    print(f"\n📍 Location: {location}, {country}")
    print(f"🌡️  Temperature: {temparature}°C")
    print(f"🤔 Feels Like: {feel}°C")
    print(f"🌧️  Condition: {condition}")
    print(f"💧 Humidity: {humidity}%")
    print(f"🌬️  Wind: {windSpeed} km/h\n")
    print(f"🕒 Last Updated: {lastUpdated}")

else:
    print("Fetch failed ❌ Check your api key" )