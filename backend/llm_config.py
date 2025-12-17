import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def get_openrouter_llm():
    """
    Configure and return the OpenRouter LLM
    """
    openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
    
    if not openrouter_api_key:
        raise ValueError("OPENROUTER_API_KEY environment variable is not set")
    
    # Using OpenAI wrapper for OpenRouter
    llm = ChatOpenAI(
        model="openai/gpt-3.5-turbo",  # You can change this to any model supported by OpenRouter
        openai_api_key=openrouter_api_key,
        openai_api_base="https://openrouter.ai/api/v1",
        temperature=0.7
    )
    
    return llm