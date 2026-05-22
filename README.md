# 🌤️ Weather App

A command-line weather application that fetches real-time weather data using the OpenWeatherMap API.

## Features
- Real-time weather data for any city worldwide
- Displays temperature, humidity, wind speed, sunrise & sunset
- Logs weather data to a JSON file
- Clean error handling for invalid cities or network issues

## Setup

```bash
pip install requests
```

Add your free API key from [openweathermap.org](https://openweathermap.org/api) in `weather.py`:
```python
API_KEY = "your_api_key_here"
```

## Usage

```bash
python weather.py
```

## Tech Stack
- Python 3
- `requests` library
- OpenWeatherMap API
