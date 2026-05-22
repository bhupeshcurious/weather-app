"""
Weather App - Fetches real-time weather data using OpenWeatherMap API
Author: Bhupesh Singh
"""

import requests
import json
from datetime import datetime


API_KEY = "your_api_key_here"  # Get free key from https://openweathermap.org/api
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city: str) -> dict:
    """Fetch weather data for a given city."""
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        if response.status_code == 404:
            print(f"City '{city}' not found. Please check the city name.")
        else:
            print(f"HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("Connection error. Please check your internet connection.")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
    return {}


def display_weather(data: dict) -> None:
    """Display weather information in a readable format."""
    if not data:
        return

    city = data["name"]
    country = data["sys"]["country"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"].capitalize()
    wind_speed = data["wind"]["speed"]
    sunrise = datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%H:%M")
    sunset = datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%H:%M")

    print("\n" + "=" * 40)
    print(f"  Weather Report: {city}, {country}")
    print("=" * 40)
    print(f"  Condition    : {description}")
    print(f"  Temperature  : {temp}°C (Feels like {feels_like}°C)")
    print(f"  Humidity     : {humidity}%")
    print(f"  Wind Speed   : {wind_speed} m/s")
    print(f"  Sunrise      : {sunrise}")
    print(f"  Sunset       : {sunset}")
    print("=" * 40)


def save_to_file(data: dict, filename: str = "weather_log.json") -> None:
    """Save weather data to a JSON file for logging."""
    if not data:
        return
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "city": data.get("name"),
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"],
    }
    try:
        with open(filename, "a") as f:
            f.write(json.dumps(log_entry) + "\n")
        print(f"\n  Data saved to {filename}")
    except IOError as e:
        print(f"Error saving data: {e}")


def main():
    print("=" * 40)
    print("       Real-Time Weather App")
    print("=" * 40)

    while True:
        city = input("\nEnter city name (or 'quit' to exit): ").strip()
        if city.lower() == "quit":
            print("Goodbye!")
            break
        if not city:
            print("City name cannot be empty.")
            continue

        data = get_weather(city)
        display_weather(data)

        if data:
            save = input("\nSave to log? (y/n): ").strip().lower()
            if save == "y":
                save_to_file(data)


if __name__ == "__main__":
    main()
