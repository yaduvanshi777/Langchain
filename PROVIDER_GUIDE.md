# Intelligent LLM Provider System

## Overview

The LangChain Learning Platform now features an **intelligent provider detection system** that automatically detects which API keys you have configured and uses the appropriate LLM provider.

## Supported Providers

- **OpenAI** (GPT-3.5, GPT-4, GPT-4o)
- **Anthropic** (Claude 3 Opus, Sonnet, Haiku)
- **Google** (Gemini Pro)

## How It Works

### Automatic Detection

The system automatically detects available providers based on your `.env` file:

```python
from src.utils.llm_provider import get_llm

# Automatically uses the best available provider
llm = get_llm()
response = llm.invoke("Hello!")
```

### Priority Order

If multiple API keys are configured, the system uses this priority:
1. **OpenAI** (most commonly used)
2. **Anthropic** (Claude)
3. **Google** (Gemini)

### Manual Provider Selection

You can explicitly choose a provider:

```python
from src.utils.llm_provider import get_provider_manager, LLMProvider

manager = get_provider_manager()

# Use Claude specifically
llm = manager.get_llm(provider=LLMProvider.ANTHROPIC)

# Use Gemini specifically
llm = manager.get_llm(provider=LLMProvider.GOOGLE)
```

### Model Selection

Choose specific models:

```python
# Use GPT-4
llm = get_llm(model="gpt-4")

# Use Claude 3 Opus
llm = manager.get_llm(
    provider=LLMProvider.ANTHROPIC,
    model="claude-3-opus-20240229"
)

# Use Gemini Pro
llm = manager.get_llm(
    provider=LLMProvider.GOOGLE,
    model="gemini-pro"
)
```

## Configuration

### Setup API Keys

Add your API keys to `.env`:

```bash
# At least one is required
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GOOGLE_API_KEY=...
```

### Check Available Providers

```python
from src.utils.llm_provider import get_provider_manager

manager = get_provider_manager()

# Check if any provider is available
if manager.has_any_provider():
    print("Ready to go!")

# Get provider information
info = manager.get_provider_info()
print(f"Available: {info['total_available']} providers")
print(f"Primary: {info['primary_provider']['name']}")
```

## Examples

### Example 1: Automatic Provider

```python
from src.utils.llm_provider import get_llm

# System automatically uses best available provider
llm = get_llm(temperature=0.7)
response = llm.invoke("Explain AI in one sentence")
print(response.content)
```

### Example 2: Compare Providers

```python
from src.utils.llm_provider import get_provider_manager

manager = get_provider_manager()

question = "What is machine learning?"

for provider in manager.get_available_providers():
    llm = manager.get_llm(provider=provider.provider)
    response = llm.invoke(question)
    print(f"{provider.display_name}: {response.content}")
```

### Example 3: Embeddings

```python
from src.utils.llm_provider import get_embeddings

# Automatically uses best available provider for embeddings
embeddings = get_embeddings()
vector = embeddings.embed_query("Hello world")
```

## Error Handling

The system provides clear error messages:

```python
try:
    llm = get_llm()
except ValueError as e:
    print(e)
    # "No LLM providers available. Please set at least one API key..."
```

## Migration Guide

### Old Way (Manual)

```python
from langchain_openai import ChatOpenAI

# Had to manually check and configure
llm = ChatOpenAI(
    model="gpt-3.5-turbo",
    api_key=os.getenv("OPENAI_API_KEY")
)
```

### New Way (Automatic)

```python
from src.utils.llm_provider import get_llm

# Automatically detects and configures
llm = get_llm()
```

## Benefits

✅ **Automatic Detection** - No manual provider checking
✅ **Graceful Fallbacks** - Uses available provider automatically
✅ **Multi-Provider Support** - Easy to switch between providers
✅ **Clean API** - Simple, intuitive interface
✅ **Type Safe** - Full type hints and validation
✅ **Error Messages** - Clear, actionable error messages

## Advanced Usage

### Custom Configuration

```python
llm = get_llm(
    model="gpt-4",
    temperature=0.9,
    max_tokens=1000,
    streaming=True
)
```

### Provider-Specific Features

```python
# OpenAI with function calling
llm = manager.get_llm(
    provider=LLMProvider.OPENAI,
    model="gpt-4",
    model_kwargs={"functions": [...]}
)

# Claude with longer context
llm = manager.get_llm(
    provider=LLMProvider.ANTHROPIC,
    model="claude-3-opus-20240229",
    max_tokens=4096
)
```

## Troubleshooting

**No providers available?**
- Check your `.env` file
- Ensure at least one API key is set
- Verify API key format (starts with `sk-` for OpenAI, `sk-ant-` for Anthropic)

**Provider not detected?**
- Reload environment: `load_dotenv()`
- Check spelling of environment variable names
- Restart your application

**Want to force a specific provider?**
```python
llm = manager.get_llm(provider=LLMProvider.ANTHROPIC)
```

## See Also

- [Security Guide](SECURITY.md) - API key protection
- [Configuration](src/utils/llm_provider.py) - Provider manager source code
