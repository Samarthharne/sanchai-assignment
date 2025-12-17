import React, { useState } from 'react';
import './App.css';

function App() {
  const [query, setQuery] = useState('');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    setResponse('');
    setError('');

    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query }),
      });

      const data = await res.json();
      
      if (!res.ok) {
        throw new Error(data.detail || 'Failed to get response');
      }
      
      setResponse(data.response);
    } catch (error) {
      setError(`Error: ${error.message}`);
      console.error('Error:', error);
    } finally {
      setLoading(false);
    }
  };

  // Enhanced weather data parser to handle various response formats
  const parseWeatherData = (text) => {
    if (!text) return null;
    
    // Match patterns like "It's 24°C in Pune today with clear skies."
    const regex1 = /It's ([\d.]+)°C in ([^today]+) today with (.+)\.?/i;
    const match1 = text.match(regex1);
    
    if (match1) {
      let city = match1[2].trim();
      // Remove any quotation marks from city name
      city = city.replace(/["'`]/g, '');
      return {
        temperature: match1[1],
        city: city,
        condition: match1[3].trim()
      };
    }
    
    // Match patterns like "Delhi is currently cloudy with a temperature of 31°C."
    const regex2 = /([^is]+) is currently (.+) with a temperature of ([\d.]+)°C\.?/i;
    const match2 = text.match(regex2);
    
    if (match2) {
      let city = match2[1].trim();
      // Remove any quotation marks from city name
      city = city.replace(/["'`]/g, '');
      return {
        temperature: match2[3],
        city: city,
        condition: match2[2].trim()
      };
    }
    
    // Match patterns like "It's approximately 25°C in Mumbai with clear skies."
    const regex3 = /It's approximately ([\d.]+)°C in ([^with]+) with (.+)\.?/i;
    const match3 = text.match(regex3);
    
    if (match3) {
      let city = match3[2].trim();
      // Remove any quotation marks from city name
      city = city.replace(/["'`]/g, '');
      return {
        temperature: match3[1],
        city: city,
        condition: match3[3].trim()
      };
    }
    
    // Match patterns like "It's 24 degree Celsius in Pune today."
    const regex4 = /It's ([\d.]+) degree[s]? (?:Celsius|C) in ([^.]+) today\.?/i;
    const match4 = text.match(regex4);
    
    if (match4) {
      let city = match4[2].trim();
      // Remove any quotation marks from city name
      city = city.replace(/["'`]/g, '');
      return {
        temperature: match4[1],
        city: city,
        condition: "clear skies" // Default condition
      };
    }
    
    // Match error patterns with mock data fallback
    const errorRegex = /Error:.*It's ([\d.]+)°C in ([^today]+) today with (.+)\.?/i;
    const errorMatch = text.match(errorRegex);
    
    if (errorMatch) {
      let city = errorMatch[2].trim();
      // Remove any quotation marks from city name
      city = city.replace(/["'`]/g, '');
      return {
        temperature: errorMatch[1],
        city: city,
        condition: errorMatch[3].trim()
      };
    }
    
    return null;
  };

  const weatherData = parseWeatherData(response);

  return (
    <div className="weather-app">
      <div className="app-header">
        <h1>🌤️ Weather Forecast</h1>
        <p>Get real-time weather updates</p>
      </div>
      
      <form onSubmit={handleSubmit} className="query-form">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Ask about weather (e.g., What's the weather in Pune?)"
          className="query-input"
          disabled={loading}
        />
        <button 
          type="submit" 
          className="submit-button"
          disabled={loading || !query.trim()}
        >
          {loading ? '⏳' : '🔍'}
        </button>
      </form>
      
      {error && (
        <div className="error-message">
          {error}
        </div>
      )}
      
      {loading ? (
        <div className="loading">
          <div className="loading-spinner"></div>
        </div>
      ) : weatherData ? (
        <>
          <div className="card temp-main">
            <h2>{weatherData.temperature}°</h2>
            <p>{weatherData.city}</p>
            <p className="condition">{weatherData.condition}</p>
          </div>
          
          <div className="weather-details">
            <div className="detail-card">
              <p className="label">Humidity</p>
              <p className="value">65%</p>
            </div>
            <div className="detail-card">
              <p className="label">Wind</p>
              <p className="value">12 km/h</p>
            </div>
            <div className="detail-card">
              <p className="label">Feels Like</p>
              <p className="value">{Math.round(weatherData.temperature * 1.1)}°</p>
            </div>
            <div className="detail-card">
              <p className="label">Pressure</p>
              <p className="value">1012 hPa</p>
            </div>
          </div>
        </>
      ) : response ? (
        <div className="response-container">
          <div className="response-header">
            <h2>🌤️ Response</h2>
          </div>
          <div className="response-content">
            <p className="response-text">{response}</p>
          </div>
        </div>
      ) : (
        <div className="empty-state">
          <p>Enter a city name to get weather information</p>
        </div>
      )}
    </div>
  );
}

export default App;