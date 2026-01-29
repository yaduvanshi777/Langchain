"""
LLM Provider Manager - Intelligent provider detection and switching.

This module automatically detects available API keys and provides
the appropriate LLM instance with graceful fallbacks.
"""
import os
from typing import Optional, Dict, Any, List, Tuple
from enum import Enum
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class LLMProvider(Enum):
    """Supported LLM providers."""
    OPENAI = "openai"
    ANTHROPIC = "anthropic"
    GOOGLE = "google"


class ProviderConfig:
    """Configuration for a specific LLM provider."""
    
    def __init__(
        self,
        provider: LLMProvider,
        api_key_env: str,
        default_model: str,
        available_models: List[str],
        display_name: str
    ):
        self.provider = provider
        self.api_key_env = api_key_env
        self.default_model = default_model
        self.available_models = available_models
        self.display_name = display_name
    
    def is_available(self) -> bool:
        """Check if this provider's API key is configured."""
        return bool(os.getenv(self.api_key_env))
    
    def get_api_key(self) -> Optional[str]:
        """Get the API key for this provider."""
        return os.getenv(self.api_key_env)


# Provider configurations
PROVIDER_CONFIGS = {
    LLMProvider.OPENAI: ProviderConfig(
        provider=LLMProvider.OPENAI,
        api_key_env="OPENAI_API_KEY",
        default_model="gpt-3.5-turbo",
        available_models=[
            "gpt-3.5-turbo",
            "gpt-4",
            "gpt-4-turbo-preview",
            "gpt-4o",
            "gpt-4o-mini"
        ],
        display_name="OpenAI"
    ),
    LLMProvider.ANTHROPIC: ProviderConfig(
        provider=LLMProvider.ANTHROPIC,
        api_key_env="ANTHROPIC_API_KEY",
        default_model="claude-3-sonnet-20240229",
        available_models=[
            "claude-3-opus-20240229",
            "claude-3-sonnet-20240229",
            "claude-3-haiku-20240307",
            "claude-3-5-sonnet-20241022"
        ],
        display_name="Anthropic (Claude)"
    ),
    LLMProvider.GOOGLE: ProviderConfig(
        provider=LLMProvider.GOOGLE,
        api_key_env="GOOGLE_API_KEY",
        default_model="gemini-pro",
        available_models=["gemini-pro", "gemini-pro-vision"],
        display_name="Google (Gemini)"
    )
}


class LLMProviderManager:
    """
    Manages LLM providers with intelligent detection and fallback.
    
    This class automatically detects which API keys are available
    and provides the appropriate LLM instance.
    """
    
    def __init__(self):
        self._available_providers: List[ProviderConfig] = []
        self._primary_provider: Optional[ProviderConfig] = None
        self._detect_providers()
    
    def _detect_providers(self):
        """Detect all available providers based on API keys."""
        # Priority order: OpenAI, Anthropic, Google
        priority_order = [
            LLMProvider.OPENAI,
            LLMProvider.ANTHROPIC,
            LLMProvider.GOOGLE
        ]
        
        for provider in priority_order:
            config = PROVIDER_CONFIGS[provider]
            if config.is_available():
                self._available_providers.append(config)
                if self._primary_provider is None:
                    self._primary_provider = config
    
    def get_available_providers(self) -> List[ProviderConfig]:
        """Get list of all available providers."""
        return self._available_providers.copy()
    
    def get_primary_provider(self) -> Optional[ProviderConfig]:
        """Get the primary (first available) provider."""
        return self._primary_provider
    
    def has_any_provider(self) -> bool:
        """Check if any provider is available."""
        return len(self._available_providers) > 0
    
    def get_llm(
        self,
        provider: Optional[LLMProvider] = None,
        model: Optional[str] = None,
        temperature: float = 0.7,
        **kwargs
    ):
        """
        Get an LLM instance for the specified or primary provider.
        
        Args:
            provider: Specific provider to use (None = use primary)
            model: Specific model to use (None = use provider default)
            temperature: Temperature parameter
            **kwargs: Additional parameters for the LLM
        
        Returns:
            LLM instance
        
        Raises:
            ValueError: If no providers are available or requested provider unavailable
        """
        if not self.has_any_provider():
            raise ValueError(
                "No LLM providers available. Please set at least one API key:\n"
                "  - OPENAI_API_KEY for OpenAI\n"
                "  - ANTHROPIC_API_KEY for Anthropic (Claude)\n"
                "  - GOOGLE_API_KEY for Google (Gemini)"
            )
        
        # Determine which provider to use
        if provider is None:
            config = self._primary_provider
        else:
            config = PROVIDER_CONFIGS.get(provider)
            if config is None or not config.is_available():
                raise ValueError(
                    f"Provider {provider.value} is not available. "
                    f"Available providers: {[p.display_name for p in self._available_providers]}"
                )
        
        # Determine which model to use
        model_name = model or config.default_model
        
        # Create and return the appropriate LLM instance
        if config.provider == LLMProvider.OPENAI:
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(
                model=model_name,
                temperature=temperature,
                api_key=config.get_api_key(),
                **kwargs
            )
        
        elif config.provider == LLMProvider.ANTHROPIC:
            from langchain_anthropic import ChatAnthropic
            return ChatAnthropic(
                model=model_name,
                temperature=temperature,
                api_key=config.get_api_key(),
                **kwargs
            )
        
        elif config.provider == LLMProvider.GOOGLE:
            from langchain_google_genai import ChatGoogleGenerativeAI
            return ChatGoogleGenerativeAI(
                model=model_name,
                temperature=temperature,
                google_api_key=config.get_api_key(),
                **kwargs
            )
        
        else:
            raise ValueError(f"Unsupported provider: {config.provider}")
    
    def get_embeddings(self, provider: Optional[LLMProvider] = None):
        """
        Get embeddings model for the specified or primary provider.
        
        Args:
            provider: Specific provider to use (None = use primary)
        
        Returns:
            Embeddings instance
        """
        if not self.has_any_provider():
            raise ValueError("No LLM providers available.")
        
        # Determine which provider to use
        if provider is None:
            config = self._primary_provider
        else:
            config = PROVIDER_CONFIGS.get(provider)
            if config is None or not config.is_available():
                raise ValueError(f"Provider {provider.value} is not available.")
        
        # Create and return the appropriate embeddings instance
        if config.provider == LLMProvider.OPENAI:
            from langchain_openai import OpenAIEmbeddings
            return OpenAIEmbeddings(api_key=config.get_api_key())
        
        elif config.provider == LLMProvider.ANTHROPIC:
            # Anthropic doesn't provide embeddings, fall back to OpenAI
            if PROVIDER_CONFIGS[LLMProvider.OPENAI].is_available():
                from langchain_openai import OpenAIEmbeddings
                return OpenAIEmbeddings(
                    api_key=PROVIDER_CONFIGS[LLMProvider.OPENAI].get_api_key()
                )
            else:
                raise ValueError(
                    "Anthropic doesn't provide embeddings. "
                    "Please set OPENAI_API_KEY for embeddings."
                )
        
        elif config.provider == LLMProvider.GOOGLE:
            from langchain_google_genai import GoogleGenerativeAIEmbeddings
            return GoogleGenerativeAIEmbeddings(
                model="models/embedding-001",
                google_api_key=config.get_api_key()
            )
    
    def get_provider_info(self) -> Dict[str, Any]:
        """Get information about available providers."""
        return {
            "available_providers": [
                {
                    "name": config.display_name,
                    "provider": config.provider.value,
                    "default_model": config.default_model,
                    "available_models": config.available_models
                }
                for config in self._available_providers
            ],
            "primary_provider": {
                "name": self._primary_provider.display_name,
                "provider": self._primary_provider.provider.value,
                "default_model": self._primary_provider.default_model
            } if self._primary_provider else None,
            "total_available": len(self._available_providers)
        }


# Global instance
_provider_manager: Optional[LLMProviderManager] = None


def get_provider_manager() -> LLMProviderManager:
    """Get the global provider manager instance."""
    global _provider_manager
    if _provider_manager is None:
        _provider_manager = LLMProviderManager()
    return _provider_manager


def get_llm(**kwargs):
    """
    Convenience function to get an LLM instance.
    
    Automatically uses the best available provider.
    """
    manager = get_provider_manager()
    return manager.get_llm(**kwargs)


def get_embeddings(**kwargs):
    """
    Convenience function to get an embeddings instance.
    
    Automatically uses the best available provider.
    """
    manager = get_provider_manager()
    return manager.get_embeddings(**kwargs)


# Legacy compatibility
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAMPLE_DOCS_DIR = os.path.join(BASE_DIR, "examples", "rag", "sample_docs")
CHROMA_DB_DIR = os.path.join(BASE_DIR, "chroma_db")
FAISS_INDEX_DIR = os.path.join(BASE_DIR, "faiss_index")
