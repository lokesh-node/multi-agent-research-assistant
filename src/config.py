import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file if available
load_dotenv()

def get_llm(temperature: float = 0.0):
    """
    Factory function to initialize and return the configured LLM instance.
    Supports Ollama (default local), OpenAI, Gemini, Groq, and Anthropic based on env settings.
    """
    provider = os.getenv("LLM_PROVIDER", "ollama").lower()

    if provider == "openai" and os.getenv("OPENAI_API_KEY"):
        try:
            from langchain_openai import ChatOpenAI
            model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            return ChatOpenAI(model=model, temperature=temperature)
        except ImportError:
            pass

    if provider == "gemini" and os.getenv("GEMINI_API_KEY"):
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
            model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
            return ChatGoogleGenerativeAI(model=model, temperature=temperature)
        except ImportError:
            pass

    if provider == "groq" and os.getenv("GROQ_API_KEY"):
        try:
            from langchain_groq import ChatGroq
            model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
            return ChatGroq(model=model, temperature=temperature)
        except ImportError:
            pass

    # Default local fallback: ChatOllama
    from langchain_ollama import ChatOllama
    model = os.getenv("OLLAMA_MODEL", "qwen3:0.6b")
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    return ChatOllama(model=model, base_url=base_url, temperature=temperature)

