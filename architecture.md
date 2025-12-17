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