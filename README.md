# 🌤️ AI-Powered Weather Assistant

A modern full-stack weather application that uses natural language processing to answer weather-related queries. Built with React, FastAPI, LangChain, and OpenRouter.

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![React](https://img.shields.io/badge/react-18.2-blue)
![FastAPI](https://img.shields.io/badge/fastapi-0.104.1-green)
![License](https://img.shields.io/badge/license-MIT-green)

## 🌟 Features

- **Natural Language Processing**: Ask weather questions in plain English
- **Real-time Weather Data**: Powered by OpenWeatherMap API
- **LLM Integration**: Uses OpenRouter with GPT-3.5 Turbo for intelligent query processing
- **Beautiful UI**: Modern glassmorphism design with dark purple gradient theme
- **Responsive Design**: Works on mobile and desktop devices
- **Mock Data Support**: Falls back to mock data when API keys are not provided

## 🏗️ Architecture

```mermaid
graph TD
    A[User] --> B[React Frontend]
    B --> C[FastAPI Backend]
    C --> D[LangChain Agent]
    D --> E[OpenRouter LLM]
    D --> F[Weather Tool]
    F --> G[OpenWeatherMap API/Mock Data]
    E --> D
    F --> D
    D --> C
    C --> B
    B --> A
```

## 🚀 Tech Stack

- **Frontend**: React + Vite
- **Backend**: FastAPI (Python)
- **LLM Framework**: LangChain
- **LLM Provider**: OpenRouter (GPT-3.5 Turbo)
- **Weather Data**: OpenWeatherMap API
- **Styling**: CSS with glassmorphism effects

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- npm/yarn
- OpenRouter API key (free tier available)
- OpenWeatherMap API key (optional, for real weather data)

## 🛠️ Installation

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   # Copy the example file and add your API keys
   cp .env.example .env
   ```

4. Edit the `.env` file and add your API keys:
   ```
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENWEATHER_API_KEY=your_openweather_api_key_here
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

## ▶️ Running the Application

1. Start the backend server:
   ```bash
   cd backend
   python main.py
   ```
   The backend will be available at `http://localhost:8001`

2. Start the frontend development server:
   ```bash
   cd frontend
   npm run dev
   ```
   The frontend will be available at `http://localhost:3001`

3. Open your browser and navigate to `http://localhost:3001`

## 🎯 Usage Examples

Ask questions like:
- "What's the weather in Pune?"
- "Weather of Delhi today?"
- "Tell me the weather in Mumbai"
- "pune weather"
- "How's the weather in Bangalore currently?"

## 📁 Project Structure

```
.
├── backend/
│   ├── main.py              # FastAPI application entry point
│   ├── agent.py             # LangChain agent implementation
│   ├── weather_agent.py     # Weather tool implementation
│   ├── llm_config.py        # LLM configuration
│   ├── requirements.txt     # Python dependencies
│   └── .env.example         # Environment variables template
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx          # Main React component
│   │   ├── App.css          # Styling
│   │   └── main.jsx         # React entry point
│   ├── index.html           # HTML template
│   └── vite.config.js       # Vite configuration
│
└── README.md                # This file
```

## 🔐 API Keys

To use the full functionality of this application, you'll need API keys:

1. **OpenRouter API Key**:
   - Sign up at [OpenRouter](https://openrouter.ai/)
   - Get your free API key
   - Add it to the `.env` file

2. **OpenWeatherMap API Key** (optional):
   - Sign up at [OpenWeatherMap](https://openweathermap.org/api)
   - Get your free API key
   - Add it to the `.env` file
   - If not provided, the app will use mock data

## 🧪 Testing API Keys

To verify your API keys are working correctly:

```bash
cd backend
python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('Keys loaded:', 'OPENROUTER_API_KEY' in os.environ, 'OPENWEATHER_API_KEY' in os.environ)"
```

## 🎨 UI Features

- **Glassmorphism Design**: Frosted glass effect cards with blur
- **Dark Purple Gradient**: Beautiful gradient background
- **Responsive Layout**: Works on all device sizes
- **Animated Elements**: Smooth transitions and hover effects
- **Weather Metrics**: Displays temperature, humidity, wind speed, and pressure

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [OpenRouter](https://openrouter.ai/) for LLM access
- [OpenWeatherMap](https://openweathermap.org/) for weather data
- [LangChain](https://langchain.com/) for LLM framework
- [Vite](https://vitejs.dev/) for frontend tooling