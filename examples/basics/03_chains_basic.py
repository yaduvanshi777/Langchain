"""
Module 1.3: Chains Basics
Learn how to chain LLM calls together.

Topics covered:
- Simple chains with LCEL (modern approach)
- Sequential processing
- Chain composition
- Passing data between chain steps
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnablePassthrough
from utils.config import check_api_key, get_model_config
from utils.helpers import print_header, print_section, print_result


def simple_chain():
    """Demonstrate a simple chain using LCEL."""
    print_section("Simple Chain (LCEL)")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create a prompt template
    prompt = ChatPromptTemplate.from_template(
        "Tell me a short joke about {topic}"
    )
    
    # Create a chain using the pipe operator
    chain = prompt | llm | StrOutputParser()
    
    # Run the chain
    result = chain.invoke({"topic": "programming"})
    
    print_result("Chain Result", result, "green")
    
    return result


def sequential_chain():
    """Demonstrate sequential processing with multiple steps."""
    print_section("Sequential Chain")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Step 1: Generate a topic
    topic_prompt = ChatPromptTemplate.from_template(
        "Suggest a random {category} topic in just 2-3 words."
    )
    topic_chain = topic_prompt | llm | StrOutputParser()
    
    # Step 2: Write about the topic
    writing_prompt = ChatPromptTemplate.from_template(
        "Write a short paragraph about: {topic}"
    )
    writing_chain = writing_prompt | llm | StrOutputParser()
    
    # Step 3: Summarize the paragraph
    summary_prompt = ChatPromptTemplate.from_template(
        "Summarize this in one sentence: {text}"
    )
    summary_chain = summary_prompt | llm | StrOutputParser()
    
    # Execute the full pipeline
    print("🔹 Step 1: Generating topic...")
    topic = topic_chain.invoke({"category": "science"})
    print_result("Generated Topic", topic, "blue")
    
    print("🔹 Step 2: Writing paragraph...")
    paragraph = writing_chain.invoke({"topic": topic})
    print_result("Paragraph", paragraph, "yellow")
    
    print("🔹 Step 3: Summarizing...")
    summary = summary_chain.invoke({"text": paragraph})
    print_result("Summary", summary, "green")


def chain_with_multiple_inputs():
    """Demonstrate chains with multiple inputs."""
    print_section("Chain with Multiple Inputs")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create a prompt that needs multiple inputs
    prompt = ChatPromptTemplate.from_template(
        """You are a {role}.
        
Task: {task}
Context: {context}

Provide your response:"""
    )
    
    # Create the chain
    chain = prompt | llm | StrOutputParser()
    
    # Invoke with multiple inputs
    result = chain.invoke({
        "role": "technical writer",
        "task": "Explain what an API is",
        "context": "The audience is non-technical business stakeholders"
    })
    
    print_result("Response", result, "green")


def chain_with_passthrough():
    """Demonstrate using RunnablePassthrough to preserve inputs."""
    print_section("Chain with Passthrough")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create a chain that passes through the original input
    prompt = ChatPromptTemplate.from_template(
        "Translate to {language}: {text}"
    )
    
    chain = (
        RunnablePassthrough.assign(
            translation=(prompt | llm | StrOutputParser())
        )
    )
    
    # Run the chain
    result = chain.invoke({
        "language": "Spanish",
        "text": "Hello, how are you?"
    })
    
    print("🔹 Chain preserved original inputs and added translation:")
    print(f"  Original text: {result['text']}")
    print(f"  Target language: {result['language']}")
    print(f"  Translation: {result['translation']}")
    print()


def chain_composition():
    """Demonstrate composing multiple chains."""
    print_section("Chain Composition")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create reusable chain components
    analyze_prompt = ChatPromptTemplate.from_template(
        "Analyze the sentiment of: {text}\nSentiment:"
    )
    analyze_chain = analyze_prompt | llm | StrOutputParser()
    
    respond_prompt = ChatPromptTemplate.from_template(
        """The user's message sentiment is: {sentiment}
Original message: {text}

Provide an appropriate response:"""
    )
    respond_chain = respond_prompt | llm | StrOutputParser()
    
    # Compose chains
    def full_pipeline(text):
        # First, analyze sentiment
        sentiment = analyze_chain.invoke({"text": text})
        print_result("Detected Sentiment", sentiment, "blue")
        
        # Then, generate response based on sentiment
        response = respond_chain.invoke({
            "sentiment": sentiment,
            "text": text
        })
        return response
    
    # Test the composed chain
    user_message = "I'm really frustrated with this bug I can't fix!"
    response = full_pipeline(user_message)
    print_result("Generated Response", response, "green")


def chain_with_fallback():
    """Demonstrate chain with error handling."""
    print_section("Chain with Error Handling")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    prompt = ChatPromptTemplate.from_template(
        "Answer this question: {question}"
    )
    
    chain = prompt | llm | StrOutputParser()
    
    try:
        # Normal execution
        result = chain.invoke({"question": "What is Python?"})
        print_result("Success", result, "green")
    except Exception as e:
        print_result("Error", f"Chain failed: {e}", "red")
        print("In production, you could use .with_fallbacks() for automatic retry")


def main():
    """Run all examples."""
    print_header("Module 1.3: Chains Basics")
    
    try:
        check_api_key("openai")
        
        simple_chain()
        sequential_chain()
        chain_with_multiple_inputs()
        chain_with_passthrough()
        chain_composition()
        chain_with_fallback()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
