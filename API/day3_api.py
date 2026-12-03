import os
import requests
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).with_name(".env"))

api_key = os.getenv("OPENWEATHER_API_KEY")
city = "Kilifi"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    temp = data["main"]["temp"]
    description = data["weather"][0]["description"]
    humidity = data["main"]["humidity"]

    print(f"Weather in {city}")
    print(f"Temperature: {temp}C")
    print(f"Condition: {description}")
    print(f"Humidity: {humidity}%")
elif response.status_code == 401:
    print("API key is invalid or not yet active. Check your .env file.")

elif response.status_code == 404:
    print(f"City not found: {city}. Check the spelling.")

elif response.status_code == 429:
    print("Too many requests. Wait before trying again.")

else:
    print(f"Error: {response.status_code} - {response.text}")