"""
weather.py - Fetches current weather using OpenWeatherMap API.
Falls back to a friendly message if no API key is configured.
"""

import requests
import logging

logger = logging.getLogger(__name__)

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


class WeatherSkill:

    def __init__(self, api_key: str = "", default_city: str = "Chennai"):
        self.api_key = api_key.strip()
        self.default_city = default_city

    def get_weather(self, city: str = "") -> str:
        city = city.strip() or self.default_city

        if not self.api_key or self.api_key == "YOUR_OPENWEATHER_API_KEY":
            return (
                f"I don't have a weather API key configured. "
                f"Please add your OpenWeatherMap key in config.json to get weather for {city}."
            )

        try:
            params = {
                "q": city,
                "appid": self.api_key,
                "units": "metric",
            }
            response = requests.get(WEATHER_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            description = data["weather"][0]["description"].capitalize()
            temp = round(data["main"]["temp"])
            feels_like = round(data["main"]["feels_like"])
            humidity = data["main"]["humidity"]
            wind = round(data["wind"]["speed"] * 3.6)  # m/s → km/h

            return (
                f"Weather in {city}: {description}. "
                f"Temperature is {temp} degrees Celsius, feels like {feels_like}. "
                f"Humidity is {humidity} percent. Wind speed is {wind} kilometres per hour."
            )

        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 404:
                return f"I couldn't find weather data for {city}. Please check the city name."
            logger.error(f"Weather HTTP error: {e}")
            return "I had trouble fetching the weather. Please try again later."
        except requests.exceptions.ConnectionError:
            return "No internet connection. I can't fetch the weather right now."
        except Exception as e:
            logger.error(f"Weather error: {e}")
            return "Something went wrong while fetching the weather."
