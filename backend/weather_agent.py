import os
from typing import Dict, Any
import requests
from dotenv import load_dotenv

load_dotenv()

class WeatherTool:
    def __init__(self):
        self.api_key = os.getenv("OPENWEATHER_API_KEY")
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        
    def get_weather(self, city: str) -> str:
        """
        Get weather information for a city
        Returns formatted weather information or an error message
        """
        
        # If no API key is provided, return mock data
        if not self.api_key:
            return self._get_mock_weather(city)
            
        try:
            params = {
                'q': city,
                'appid': self.api_key,
                'units': 'metric'
            }
            
            response = requests.get(self.base_url, params=params)
            
            if response.status_code == 200:
                data = response.json()
                temperature = data['main']['temp']
                description = data['weather'][0]['description']
                return f"It's {temperature}°C in {city} today with {description}."
            elif response.status_code == 401:
                # Invalid API key
                return f"Error: Invalid OpenWeatherMap API key. Using mock data instead. {self._get_mock_weather(city)}"
            elif response.status_code == 404:
                # City not found
                return f"Error: City '{city}' not found. {self._get_mock_weather(city)}"
            else:
                # Other API error
                return f"Error: OpenWeatherMap API returned status {response.status_code}. Using mock data instead. {self._get_mock_weather(city)}"
        except requests.exceptions.RequestException as e:
            # Network error
            return f"Error: Network issue while contacting weather service. Using mock data instead. {self._get_mock_weather(city)}"
        except Exception as e:
            # Other error
            return f"Error: Unexpected issue while getting weather data. Using mock data instead. {self._get_mock_weather(city)}"
    
    def _get_mock_weather(self, city: str) -> str:
        """
        Return mock weather data for demonstration purposes
        """
        mock_data = {
            "pune": "It's 24°C in Pune today with clear skies.",
            "delhi": "Delhi is currently cloudy with a temperature of 31°C.",
            "mumbai": "Mumbai has partly cloudy weather with a temperature of 28°C.",
            "bangalore": "Bangalore is pleasant with 22°C and sunny skies.",
            "chennai": "Chennai is hot with 33°C and clear skies."
        }
        
        city_lower = city.lower()
        if city_lower in mock_data:
            return mock_data[city_lower]
        else:
            # Default response for unknown cities
            return f"It's approximately 25°C in {city} today with clear skies."

def create_weather_tool():
    """
    Create a weather tool for weather information
    """
    weather_tool = WeatherTool()
    
    # Create a simple object that mimics the LangChain Tool interface
    class SimpleTool:
        def __init__(self, tool_instance):
            self.func = tool_instance.get_weather
    
    return SimpleTool(weather_tool)