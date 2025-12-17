# Contributing to Weather Assistant

Thank you for your interest in contributing to the Weather Assistant project! This document provides guidelines and information to help you contribute effectively.

## 📋 Table of Contents

- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Code Style](#code-style)
- [Submitting Changes](#submitting-changes)
- [Reporting Issues](#reporting-issues)

## 🚀 Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/yourusername/weather-assistant.git`
3. Create a new branch for your feature or bugfix: `git checkout -b feature-name`

## 💻 Development Setup

### Backend Requirements
- Python 3.8+
- Dependencies listed in `backend/requirements.txt`

### Frontend Requirements
- Node.js 16+
- npm or yarn

### Installation Steps

1. Backend setup:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. Frontend setup:
   ```bash
   cd frontend
   npm install
   ```

## 🎨 Code Style

### Python (Backend)
- Follow PEP 8 guidelines
- Use descriptive variable and function names
- Include docstrings for all functions and classes
- Keep functions small and focused

### JavaScript/JSX (Frontend)
- Use consistent indentation (2 spaces)
- Use camelCase for variables and functions
- Use PascalCase for components
- Include comments for complex logic

### CSS
- Use descriptive class names
- Follow BEM methodology where appropriate
- Use CSS variables for consistent theming

## 📤 Submitting Changes

1. Ensure your code follows the style guidelines
2. Write clear, descriptive commit messages
3. Test your changes thoroughly
4. Push to your fork
5. Submit a pull request to the main repository

### Pull Request Guidelines
- Provide a clear title and description
- Reference any related issues
- Include screenshots for UI changes
- Keep PRs focused on a single feature or bugfix

## 🐛 Reporting Issues

When reporting issues, please include:
- A clear description of the problem
- Steps to reproduce
- Expected vs. actual behavior
- Screenshots if applicable
- Your environment (OS, browser, Python version, etc.)

## 🧪 Testing

While formal tests aren't currently implemented, please ensure:
- The application starts without errors
- Weather queries return appropriate responses
- UI elements display correctly
- API integrations work as expected

## 📚 Additional Resources

- [Project README](README.md)
- [OpenRouter Documentation](https://openrouter.ai/docs)
- [OpenWeatherMap API Documentation](https://openweathermap.org/api)
- [LangChain Documentation](https://docs.langchain.com/docs/)