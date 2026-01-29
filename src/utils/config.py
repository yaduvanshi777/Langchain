"""
Configuration and environment management for LangChain learning application.

This module now uses the intelligent LLM provider manager.
For LLM instances, use: from src.utils.llm_provider import get_llm, get_embeddings
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API Keys (for backward compatibility)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Model Configuration (legacy - use provider manager instead)
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
ANTHROPIC_MODEL = os.getenv("ANTHROPIC_MODEL", "claude-3-sonnet-20240229")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAMPLE_DOCS_DIR = os.path.join(BASE_DIR, "examples", "rag", "sample_docs")
CHROMA_DB_DIR = os.path.join(BASE_DIR, "chroma_db")
FAISS_INDEX_DIR = os.path.join(BASE_DIR, "faiss_index")


# Legacy functions for backward compatibility
def check_api_key(provider="openai"):
    """
    Check if the required API key is set.
    
    DEPRECATED: Use get_provider_manager().has_any_provider() instead
    """
    if provider.lower() == "openai":
        if not OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY not found in environment variables. "
                "Please set it in your .env file."
            )
    elif provider.lower() == "anthropic":
        if not ANTHROPIC_API_KEY:
            raise ValueError(
                "ANTHROPIC_API_KEY not found in environment variables. "
                "Please set it in your .env file."
            )


def get_model_config(provider="openai"):
    """
    Get model configuration for the specified provider.
    
    DEPRECATED: Use get_provider_manager().get_llm() instead
    """
    if provider.lower() == "openai":
        return {
            "model": OPENAI_MODEL,
            "temperature": TEMPERATURE,
            "api_key": OPENAI_API_KEY
        }
    elif provider.lower() == "anthropic":
        return {
            "model": ANTHROPIC_MODEL,
            "temperature": TEMPERATURE,
            "api_key": ANTHROPIC_API_KEY
        }
    else:
        raise ValueError(f"Unknown provider: {provider}")

