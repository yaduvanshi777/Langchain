"""
Module 1.1: LLM Basics
Learn how to interact with LLMs directly using LangChain.

Topics covered:
- Direct LLM calls with OpenAI
- Streaming responses
- Token counting
- Temperature and parameter tuning
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI
from utils.config import check_api_key, get_model_config
from utils.helpers import print_header, print_section, print_result


def basic_llm_call():
    """Demonstrate a basic LLM call."""
    print_section("Basic LLM Call")
    
    # Initialize the LLM
    config = get_model_config("openai")
    llm = ChatOpenAI(
        model=config["model"],
        temperature=config["temperature"],
        api_key=config["api_key"]
    )
    
    # Make a simple call
    response = llm.invoke("Explain what LangChain is in one sentence.")
    print_result("Response", response.content, "green")
    
    return response


def llm_with_parameters():
    """Demonstrate LLM calls with different parameters."""
    print_section("LLM with Different Parameters")
    
    config = get_model_config("openai")
    
    # Low temperature (more deterministic)
    print("🔹 Low Temperature (0.1) - More Deterministic:")
    llm_low = ChatOpenAI(
        model=config["model"],
        temperature=0.1,
        api_key=config["api_key"]
    )
    response_low = llm_low.invoke("Write a creative story opening in one sentence.")
    print_result("Response", response_low.content, "blue")
    
    # High temperature (more creative)
    print("🔹 High Temperature (1.5) - More Creative:")
    llm_high = ChatOpenAI(
        model=config["model"],
        temperature=1.5,
        api_key=config["api_key"]
    )
    response_high = llm_high.invoke("Write a creative story opening in one sentence.")
    print_result("Response", response_high.content, "yellow")


def streaming_response():
    """Demonstrate streaming responses."""
    print_section("Streaming Response")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(
        model=config["model"],
        temperature=config["temperature"],
        api_key=config["api_key"],
        streaming=True
    )
    
    print("🔹 Streaming output (watch it appear word by word):\n")
    
    for chunk in llm.stream("Write a short poem about artificial intelligence."):
        print(chunk.content, end="", flush=True)
    
    print("\n")


def token_counting():
    """Demonstrate token counting and cost estimation."""
    print_section("Token Counting")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(
        model=config["model"],
        temperature=config["temperature"],
        api_key=config["api_key"]
    )
    
    prompt = "Explain quantum computing in simple terms."
    response = llm.invoke(prompt)
    
    # Get token usage from response metadata
    if hasattr(response, 'response_metadata'):
        token_usage = response.response_metadata.get('token_usage', {})
        
        print(f"Prompt tokens: {token_usage.get('prompt_tokens', 'N/A')}")
        print(f"Completion tokens: {token_usage.get('completion_tokens', 'N/A')}")
        print(f"Total tokens: {token_usage.get('total_tokens', 'N/A')}")
        
        # Rough cost estimation (GPT-3.5-turbo pricing as of 2024)
        total_tokens = token_usage.get('total_tokens', 0)
        estimated_cost = (total_tokens / 1000) * 0.002  # $0.002 per 1K tokens
        print(f"\nEstimated cost: ${estimated_cost:.6f}")
    
    print_result("Response", response.content, "green")


def batch_processing():
    """Demonstrate batch processing multiple prompts."""
    print_section("Batch Processing")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(
        model=config["model"],
        temperature=config["temperature"],
        api_key=config["api_key"]
    )
    
    prompts = [
        "What is Python?",
        "What is JavaScript?",
        "What is Rust?"
    ]
    
    print("🔹 Processing multiple prompts in batch:\n")
    
    responses = llm.batch(prompts)
    
    for i, (prompt, response) in enumerate(zip(prompts, responses), 1):
        print(f"Question {i}: {prompt}")
        print(f"Answer: {response.content}\n")


def main():
    """Run all examples."""
    print_header("Module 1.1: LLM Basics")
    
    try:
        # Check if API key is set
        check_api_key("openai")
        
        # Run examples
        basic_llm_call()
        llm_with_parameters()
        streaming_response()
        token_counting()
        batch_processing()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.")
        print("Copy .env.example to .env and add your API key.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
