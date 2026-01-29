"""
Module 2.1: LCEL Basics
Learn LangChain Expression Language - the modern way to build chains.

Topics covered:
- Pipe operator for chaining
- Runnable sequences
- Parallel execution
- RunnablePassthrough and RunnableLambda
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnablePassthrough, RunnableLambda, RunnableParallel
from utils.config import check_api_key, get_model_config
from utils.helpers import print_header, print_section, print_result


def pipe_operator_basics():
    """Demonstrate the pipe operator for chaining."""
    print_section("Pipe Operator Basics")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Build a chain using the pipe operator
    prompt = ChatPromptTemplate.from_template("Tell me a fact about {topic}")
    chain = prompt | llm | StrOutputParser()
    
    print("🔹 Chain structure: prompt | llm | parser")
    
    result = chain.invoke({"topic": "Python"})
    print_result("Result", result, "green")


def runnable_sequence():
    """Demonstrate explicit runnable sequences."""
    print_section("Runnable Sequence")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create multiple steps
    step1 = ChatPromptTemplate.from_template("What is {concept}?")
    step2 = llm
    step3 = StrOutputParser()
    step4 = RunnableLambda(lambda x: x.upper())  # Transform to uppercase
    
    # Chain them together
    chain = step1 | step2 | step3 | step4
    
    result = chain.invoke({"concept": "machine learning"})
    print_result("Result (uppercased)", result, "green")


def parallel_execution():
    """Demonstrate parallel execution of multiple chains."""
    print_section("Parallel Execution")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create different prompts for parallel execution
    joke_chain = (
        ChatPromptTemplate.from_template("Tell a short joke about {topic}")
        | llm
        | StrOutputParser()
    )
    
    fact_chain = (
        ChatPromptTemplate.from_template("Tell an interesting fact about {topic}")
        | llm
        | StrOutputParser()
    )
    
    # Run them in parallel
    parallel_chain = RunnableParallel(
        joke=joke_chain,
        fact=fact_chain
    )
    
    result = parallel_chain.invoke({"topic": "cats"})
    
    print_result("Joke", result["joke"], "yellow")
    print_result("Fact", result["fact"], "blue")


def runnable_passthrough_demo():
    """Demonstrate RunnablePassthrough to preserve inputs."""
    print_section("RunnablePassthrough")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create a chain that preserves the input
    prompt = ChatPromptTemplate.from_template("Translate to French: {text}")
    
    chain = RunnablePassthrough.assign(
        french_translation=(prompt | llm | StrOutputParser())
    )
    
    result = chain.invoke({"text": "Hello, world!"})
    
    print("🔹 Original input preserved:")
    print(f"  Original: {result['text']}")
    print(f"  Translation: {result['french_translation']}")
    print()


def runnable_lambda_demo():
    """Demonstrate RunnableLambda for custom transformations."""
    print_section("RunnableLambda")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Custom transformation functions
    def add_context(input_dict):
        """Add context to the input."""
        return {
            "topic": input_dict["topic"],
            "context": f"Explain {input_dict['topic']} to a beginner"
        }
    
    def format_output(text):
        """Format the output."""
        return f"📚 EXPLANATION:\n{text}\n{'=' * 50}"
    
    # Build chain with lambdas
    chain = (
        RunnableLambda(add_context)
        | ChatPromptTemplate.from_template("{context}")
        | llm
        | StrOutputParser()
        | RunnableLambda(format_output)
    )
    
    result = chain.invoke({"topic": "blockchain"})
    print_result("Formatted Result", result, "green")


def complex_lcel_chain():
    """Demonstrate a complex LCEL chain with multiple features."""
    print_section("Complex LCEL Chain")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Step 1: Parallel analysis
    analysis_chain = RunnableParallel(
        pros=(
            ChatPromptTemplate.from_template("List 2 pros of {technology}")
            | llm
            | StrOutputParser()
        ),
        cons=(
            ChatPromptTemplate.from_template("List 2 cons of {technology}")
            | llm
            | StrOutputParser()
        )
    )
    
    # Step 2: Combine results
    def combine_analysis(analysis):
        return {
            "technology": "the technology",
            "analysis": f"PROS:\n{analysis['pros']}\n\nCONS:\n{analysis['cons']}"
        }
    
    # Step 3: Generate summary
    summary_chain = (
        ChatPromptTemplate.from_template(
            "Based on this analysis, provide a brief recommendation:\n\n{analysis}"
        )
        | llm
        | StrOutputParser()
    )
    
    # Full chain
    full_chain = (
        analysis_chain
        | RunnableLambda(combine_analysis)
        | RunnablePassthrough.assign(recommendation=summary_chain)
    )
    
    result = full_chain.invoke({"technology": "GraphQL"})
    
    print_result("Analysis", result["analysis"], "blue")
    print_result("Recommendation", result["recommendation"], "green")


def chain_with_itemgetter():
    """Demonstrate using itemgetter for selecting specific keys."""
    print_section("Chain with Itemgetter")
    
    from operator import itemgetter
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create a chain that only uses specific input keys
    prompt = ChatPromptTemplate.from_template(
        "Write a {length} story about {topic}"
    )
    
    # Use itemgetter to select specific keys
    chain = (
        {
            "length": itemgetter("length"),
            "topic": itemgetter("topic")
        }
        | prompt
        | llm
        | StrOutputParser()
    )
    
    # Input with extra keys
    result = chain.invoke({
        "length": "one-sentence",
        "topic": "time travel",
        "extra_key": "this will be ignored"
    })
    
    print_result("Story", result, "green")


def main():
    """Run all examples."""
    print_header("Module 2.1: LCEL Basics")
    
    try:
        check_api_key("openai")
        
        pipe_operator_basics()
        runnable_sequence()
        parallel_execution()
        runnable_passthrough_demo()
        runnable_lambda_demo()
        complex_lcel_chain()
        chain_with_itemgetter()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
