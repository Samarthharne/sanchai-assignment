import os
import re
from typing import Dict, Any
from weather_agent import create_weather_tool
from llm_config import get_openrouter_llm

def is_weather_query(query: str) -> bool:
    """
    Simple heuristic to determine if a query is weather-related
    """
    weather_keywords = ['weather', 'temperature', 'climate', 'forecast', 'rain', 'snow', 'sunny', 'cloudy', 'wind']
    query_lower = query.lower()
    return any(keyword in query_lower for keyword in weather_keywords)

def extract_city_name(query: str) -> str:
    """
    Improved heuristic to extract city name from query
    """
    # Convert to lowercase for easier matching
    query_lower = query.lower().strip()
    
    # Remove common suffixes that might interfere with city name extraction
    query_lower = re.sub(r'\sweather$', '', query_lower)
    
    # Handle "city weather" pattern (e.g., "pune weather")
    weather_suffix_pattern = r'^([^.?!]+)\s+weather$'
    weather_match = re.match(weather_suffix_pattern, query_lower)
    if weather_match:
        city = weather_match.group(1).strip()
        # Remove any quotation marks
        city = re.sub(r'["\'`]', '', city).strip()
        return city.title()
    
    # Remove common temporal suffixes
    query_lower = re.sub(r'\stoday|\snow|\scurrently|\sright\snow', '', query_lower)
    
    # Common patterns for city extraction
    patterns = [
        r"weather (?:of|in|for|at) ([^.?!]+)",
        r"weather ([^.?!]+)",
        r"(?:tell me|what is|what's|whats) (?:the )?weather (?:of|in|for|at) ([^.?!]+)",
        r"(?:tell me|what is|what's|whats) (?:the )?weather ([^.?!]+)",
        r"how(?:'s| is) the weather (?:in|at|for) ([^.?!]+)",
        r"how(?:'s| is) the weather ([^.?!]+)"
    ]
    
    for pattern in patterns:
        match = re.search(pattern, query_lower)
        if match:
            city = match.group(1).strip()
            # Remove trailing punctuation and common words
            city = re.sub(r'[.?!]+$', '', city)
            city = re.sub(r'\stoday|\snow|\scurrently|\sright\snow', '', city).strip()
            # Remove any quotation marks
            city = re.sub(r'["\'`]', '', city).strip()
            # Handle cases like "weather of delhi today" -> "delhi"
            return city.title()
    
    # Fallback: try to get the first significant word as city name
    words = query_lower.split()
    if words:
        # Remove common non-city words
        filtered_words = [word for word in words if word not in ['weather', 'today', 'now', 'currently']]
        if filtered_words:
            city = filtered_words[0].rstrip('.?!').title()
            # Remove any quotation marks
            city = re.sub(r'["\'`]', '', city)
            return city
    
    return "Unknown"

def process_query(query: str) -> str:
    """
    Process a user query through the weather agent
    """
    try:
        # Check if this is a weather-related query
        if not is_weather_query(query):
            return "I'm a weather assistant. Please ask me about weather-related queries."
        
        # Extract city name
        city = extract_city_name(query)
        
        # Get weather information
        weather_tool = create_weather_tool()
        weather_info = weather_tool.func(city)
        
        return weather_info
    except Exception as e:
        return f"Sorry, I encountered an error while processing your request: {str(e)}"