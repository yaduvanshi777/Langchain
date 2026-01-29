"""
Module 2.2: LCEL Advanced
Advanced LCEL patterns for production use.

Topics covered:
- Branching and routing
- Fallbacks and retries
- Streaming with LCEL
- Batch processing
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnableLambda, RunnableBranch
from utils.config import check_api_key, get_model_config
from utils.helpers import print_header, print_section, print_result


def branching_demo():
    """Demonstrate conditional branching in chains."""
    print_section("Branching and Routing")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Define different chains for different cases
    technical_chain = (
        ChatPromptTemplate.from_template(
            "Provide a technical explanation of {topic} with code examples"
        )
        | llm
        | StrOutputParser()
    )
    
    simple_chain = (
        ChatPromptTemplate.from_template(
            "Explain {topic} in simple terms for beginners"
        )
        | llm
        | StrOutputParser()
    )
    
    # Create a branch based on input
    branch = RunnableBranch(
        (lambda x: x.get("level") == "advanced", technical_chain),
        (lambda x: x.get("level") == "beginner", simple_chain),
        simple_chain  # default
    )
    
    # Test with different levels
    print("🔹 Beginner level:")
    result1 = branch.invoke({"topic": "APIs", "level": "beginner"})
    print_result("Explanation", result1, "blue")
    
    print("🔹 Advanced level:")
    result2 = branch.invoke({"topic": "APIs", "level": "advanced"})
    print_result("Explanation", result2, "green")


def fallback_demo():
    """Demonstrate fallback chains for error handling."""
    print_section("Fallbacks")
    
    config = get_model_config("openai")
    
    # Primary chain (might fail)
    primary_llm = ChatOpenAI(
        **config,
        model="gpt-4"  # More expensive model
    )
    
    # Fallback chain
    fallback_llm = ChatOpenAI(
        **config,
        model="gpt-3.5-turbo"  # Cheaper fallback
    )
    
    prompt = ChatPromptTemplate.from_template("Explain {topic}")
    
    # Create chain with fallback
    chain = (
        prompt
        | primary_llm.with_fallbacks([fallback_llm])
        | StrOutputParser()
    )
    
    result = chain.invoke({"topic": "quantum computing"})
    print_result("Result (with fallback)", result, "green")
    print("Note: If GPT-4 fails, it automatically falls back to GPT-3.5-turbo")


def streaming_demo():
    """Demonstrate streaming with LCEL."""
    print_section("Streaming with LCEL")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config, streaming=True)
    
    prompt = ChatPromptTemplate.from_template(
        "Write a short paragraph about {topic}"
    )
    
    chain = prompt | llm | StrOutputParser()
    
    print("🔹 Streaming output:\n")
    
    for chunk in chain.stream({"topic": "space exploration"}):
        print(chunk, end="", flush=True)
    
    print("\n")


def batch_processing_demo():
    """Demonstrate batch processing with LCEL."""
    print_section("Batch Processing")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    prompt = ChatPromptTemplate.from_template(
        "What is the capital of {country}?"
    )
    
    chain = prompt | llm | StrOutputParser()
    
    # Process multiple inputs in batch
    inputs = [
        {"country": "France"},
        {"country": "Japan"},
        {"country": "Brazil"},
        {"country": "Egypt"}
    ]
    
    print("🔹 Processing batch of countries:\n")
    
    results = chain.batch(inputs)
    
    for input_data, result in zip(inputs, results):
        print(f"{input_data['country']}: {result}")
    print()


def async_streaming_demo():
    """Demonstrate async streaming (conceptual example)."""
    print_section("Async Streaming (Conceptual)")
    
    print("""
🔹 Async streaming allows non-blocking operations:

```python
async for chunk in chain.astream(input):
    print(chunk, end="", flush=True)
```

Benefits:
- Non-blocking I/O
- Better performance for multiple concurrent requests
- Ideal for web applications

Note: This is a conceptual example. In production, use:
- chain.astream() for async streaming
- chain.ainvoke() for async invocation
- chain.abatch() for async batch processing
""")


def retry_demo():
    """Demonstrate retry logic."""
    print_section("Retry Logic")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    prompt = ChatPromptTemplate.from_template("Explain {topic}")
    
    # Create chain with retry
    chain = (
        prompt
        | llm.with_retry(
            stop_after_attempt=3,
            wait_exponential_jitter=True
        )
        | StrOutputParser()
    )
    
    result = chain.invoke({"topic": "neural networks"})
    print_result("Result (with retry)", result, "green")
    print("Note: If the LLM call fails, it will retry up to 3 times with exponential backoff")


def configurable_chain():
    """Demonstrate configurable chains."""
    print_section("Configurable Chains")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    prompt = ChatPromptTemplate.from_template("{input}")
    chain = prompt | llm | StrOutputParser()
    
    # Configure at runtime
    result = chain.invoke(
        {"input": "What is LangChain?"},
        config={"metadata": {"user_id": "123", "session_id": "abc"}}
    )
    
    print_result("Result", result, "green")
    print("Note: You can pass configuration like metadata, tags, or callbacks at runtime")


def main():
    """Run all examples."""
    print_header("Module 2.2: LCEL Advanced")
    
    try:
        check_api_key("openai")
        
        branching_demo()
        fallback_demo()
        streaming_demo()
        batch_processing_demo()
        async_streaming_demo()
        retry_demo()
        configurable_chain()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
