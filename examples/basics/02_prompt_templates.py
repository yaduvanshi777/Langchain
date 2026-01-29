"""
Module 1.2: Prompt Templates
Learn how to create reusable prompt templates.

Topics covered:
- Simple prompt templates
- Few-shot prompting
- Chat prompt templates
- System/Human/AI message formatting
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI
from langchain.prompts import (
    PromptTemplate,
    ChatPromptTemplate,
    FewShotPromptTemplate,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
    AIMessagePromptTemplate
)
from utils.config import check_api_key, get_model_config
from utils.helpers import print_header, print_section, print_result


def simple_prompt_template():
    """Demonstrate simple prompt templates."""
    print_section("Simple Prompt Template")
    
    # Create a simple template
    template = "Tell me a {adjective} fact about {topic}."
    prompt = PromptTemplate(
        input_variables=["adjective", "topic"],
        template=template
    )
    
    # Format the prompt
    formatted = prompt.format(adjective="interesting", topic="Python programming")
    print_result("Template", template, "blue")
    print_result("Formatted Prompt", formatted, "green")
    
    # Use with LLM
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    response = llm.invoke(formatted)
    print_result("Response", response.content, "yellow")


def few_shot_prompting():
    """Demonstrate few-shot prompting."""
    print_section("Few-Shot Prompting")
    
    # Define examples
    examples = [
        {
            "word": "happy",
            "antonym": "sad"
        },
        {
            "word": "tall",
            "antonym": "short"
        },
        {
            "word": "fast",
            "antonym": "slow"
        }
    ]
    
    # Create example template
    example_template = """
Word: {word}
Antonym: {antonym}
"""
    
    example_prompt = PromptTemplate(
        input_variables=["word", "antonym"],
        template=example_template
    )
    
    # Create few-shot template
    few_shot_prompt = FewShotPromptTemplate(
        examples=examples,
        example_prompt=example_prompt,
        prefix="Give the antonym of every word:",
        suffix="Word: {input}\nAntonym:",
        input_variables=["input"]
    )
    
    # Format and use
    formatted = few_shot_prompt.format(input="big")
    print_result("Few-Shot Prompt", formatted, "blue")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    response = llm.invoke(formatted)
    print_result("Response", response.content, "green")


def chat_prompt_template():
    """Demonstrate chat prompt templates."""
    print_section("Chat Prompt Template")
    
    # Create a chat template
    chat_template = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that translates {input_language} to {output_language}."),
        ("human", "{text}")
    ])
    
    # Format the messages
    messages = chat_template.format_messages(
        input_language="English",
        output_language="French",
        text="Hello, how are you?"
    )
    
    print("🔹 Chat Messages:")
    for msg in messages:
        print(f"  {msg.type}: {msg.content}")
    print()
    
    # Use with LLM
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    response = llm.invoke(messages)
    print_result("Translation", response.content, "green")


def system_human_ai_messages():
    """Demonstrate explicit message types."""
    print_section("System/Human/AI Messages")
    
    # Create message templates
    system_template = SystemMessagePromptTemplate.from_template(
        "You are an expert {role}. Provide concise, accurate answers."
    )
    
    human_template = HumanMessagePromptTemplate.from_template(
        "{question}"
    )
    
    # Combine into chat template
    chat_template = ChatPromptTemplate.from_messages([
        system_template,
        human_template
    ])
    
    # Format messages
    messages = chat_template.format_messages(
        role="Python developer",
        question="What is the difference between a list and a tuple in Python?"
    )
    
    print("🔹 Formatted Messages:")
    for msg in messages:
        print(f"  [{msg.type.upper()}]: {msg.content}")
    print()
    
    # Get response
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    response = llm.invoke(messages)
    print_result("Expert Response", response.content, "green")


def partial_prompts():
    """Demonstrate partial prompt templates."""
    print_section("Partial Prompts")
    
    # Create a template with multiple variables
    template = PromptTemplate(
        input_variables=["language", "task", "detail_level"],
        template="As a {language} expert, {task}. Provide a {detail_level} explanation."
    )
    
    # Create a partial template with some variables pre-filled
    python_template = template.partial(language="Python")
    
    # Now only need to provide remaining variables
    formatted = python_template.format(
        task="explain list comprehensions",
        detail_level="detailed"
    )
    
    print_result("Partial Template", formatted, "blue")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    response = llm.invoke(formatted)
    print_result("Response", response.content, "green")


def template_composition():
    """Demonstrate composing templates."""
    print_section("Template Composition")
    
    # Create base templates
    intro_template = "You are a {profession}."
    task_template = "Your task is to {task}."
    style_template = "Use a {style} tone."
    
    # Combine templates
    full_template = f"{intro_template}\n{task_template}\n{style_template}\n\nNow, {action}"
    
    prompt = PromptTemplate(
        input_variables=["profession", "task", "style", "action"],
        template=full_template
    )
    
    formatted = prompt.format(
        profession="data scientist",
        task="explain complex concepts simply",
        style="friendly and conversational",
        action="explain what a neural network is"
    )
    
    print_result("Composed Template", formatted, "blue")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    response = llm.invoke(formatted)
    print_result("Response", response.content, "green")


def main():
    """Run all examples."""
    print_header("Module 1.2: Prompt Templates")
    
    try:
        check_api_key("openai")
        
        simple_prompt_template()
        few_shot_prompting()
        chat_prompt_template()
        system_human_ai_messages()
        partial_prompts()
        template_composition()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
