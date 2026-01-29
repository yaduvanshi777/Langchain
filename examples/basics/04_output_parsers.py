"""
Module 1.4: Output Parsers
Learn how to parse and structure LLM outputs.

Topics covered:
- String output parser
- Structured output with Pydantic
- JSON parser
- List and comma-separated parsers
- Custom parsers
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from typing import List
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import (
    StrOutputParser,
    PydanticOutputParser,
    CommaSeparatedListOutputParser,
    StructuredOutputParser,
    ResponseSchema
)
from utils.config import check_api_key, get_model_config
from utils.helpers import print_header, print_section, print_result, print_dict


def string_parser():
    """Demonstrate basic string output parser."""
    print_section("String Output Parser")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    prompt = ChatPromptTemplate.from_template(
        "Write a one-sentence summary of {topic}"
    )
    
    parser = StrOutputParser()
    chain = prompt | llm | parser
    
    result = chain.invoke({"topic": "machine learning"})
    
    print(f"Output type: {type(result)}")
    print_result("Parsed Output", result, "green")


def pydantic_parser():
    """Demonstrate Pydantic output parser for structured data."""
    print_section("Pydantic Output Parser")
    
    # Define the desired output structure
    class Person(BaseModel):
        name: str = Field(description="The person's name")
        age: int = Field(description="The person's age")
        occupation: str = Field(description="The person's occupation")
        hobbies: List[str] = Field(description="List of hobbies")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create parser
    parser = PydanticOutputParser(pydantic_object=Person)
    
    # Create prompt with format instructions
    prompt = ChatPromptTemplate.from_template(
        """Generate a fictional person profile.

{format_instructions}

Make the person a software engineer."""
    )
    
    # Build chain
    chain = prompt | llm | parser
    
    # Invoke
    result = chain.invoke({
        "format_instructions": parser.get_format_instructions()
    })
    
    print(f"Output type: {type(result)}")
    print(f"Name: {result.name}")
    print(f"Age: {result.age}")
    print(f"Occupation: {result.occupation}")
    print(f"Hobbies: {', '.join(result.hobbies)}")
    print()


def comma_separated_parser():
    """Demonstrate comma-separated list parser."""
    print_section("Comma-Separated List Parser")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    parser = CommaSeparatedListOutputParser()
    
    prompt = ChatPromptTemplate.from_template(
        """List 5 programming languages.

{format_instructions}"""
    )
    
    chain = prompt | llm | parser
    
    result = chain.invoke({
        "format_instructions": parser.get_format_instructions()
    })
    
    print(f"Output type: {type(result)}")
    print("Parsed list:")
    for i, item in enumerate(result, 1):
        print(f"  {i}. {item}")
    print()


def structured_parser():
    """Demonstrate structured output parser with response schemas."""
    print_section("Structured Output Parser")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Define response schemas
    response_schemas = [
        ResponseSchema(
            name="title",
            description="The title of the book"
        ),
        ResponseSchema(
            name="author",
            description="The author of the book"
        ),
        ResponseSchema(
            name="genre",
            description="The genre of the book"
        ),
        ResponseSchema(
            name="summary",
            description="A brief summary of the book"
        )
    ]
    
    parser = StructuredOutputParser.from_response_schemas(response_schemas)
    
    prompt = ChatPromptTemplate.from_template(
        """Provide information about a famous science fiction book.

{format_instructions}"""
    )
    
    chain = prompt | llm | parser
    
    result = chain.invoke({
        "format_instructions": parser.get_format_instructions()
    })
    
    print(f"Output type: {type(result)}")
    print("\nParsed book information:")
    print_dict(result)
    print()


def nested_pydantic_parser():
    """Demonstrate nested Pydantic models."""
    print_section("Nested Pydantic Parser")
    
    # Define nested models
    class Address(BaseModel):
        street: str
        city: str
        country: str
    
    class Company(BaseModel):
        name: str = Field(description="Company name")
        industry: str = Field(description="Industry sector")
        employee_count: int = Field(description="Number of employees")
        headquarters: Address = Field(description="Headquarters address")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    parser = PydanticOutputParser(pydantic_object=Company)
    
    prompt = ChatPromptTemplate.from_template(
        """Generate a fictional tech company profile.

{format_instructions}"""
    )
    
    chain = prompt | llm | parser
    
    result = chain.invoke({
        "format_instructions": parser.get_format_instructions()
    })
    
    print(f"Company: {result.name}")
    print(f"Industry: {result.industry}")
    print(f"Employees: {result.employee_count}")
    print(f"HQ: {result.headquarters.street}, {result.headquarters.city}, {result.headquarters.country}")
    print()


def multiple_outputs():
    """Demonstrate parsing multiple structured outputs."""
    print_section("Multiple Structured Outputs")
    
    class Task(BaseModel):
        task_name: str = Field(description="Name of the task")
        priority: str = Field(description="Priority: high, medium, or low")
        estimated_hours: int = Field(description="Estimated hours to complete")
    
    class TaskList(BaseModel):
        tasks: List[Task] = Field(description="List of tasks")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    parser = PydanticOutputParser(pydantic_object=TaskList)
    
    prompt = ChatPromptTemplate.from_template(
        """Generate a list of 3 tasks for building a simple web application.

{format_instructions}"""
    )
    
    chain = prompt | llm | parser
    
    result = chain.invoke({
        "format_instructions": parser.get_format_instructions()
    })
    
    print("Generated Task List:")
    for i, task in enumerate(result.tasks, 1):
        print(f"\n{i}. {task.task_name}")
        print(f"   Priority: {task.priority}")
        print(f"   Estimated: {task.estimated_hours} hours")
    print()


def main():
    """Run all examples."""
    print_header("Module 1.4: Output Parsers")
    
    try:
        check_api_key("openai")
        
        string_parser()
        pydantic_parser()
        comma_separated_parser()
        structured_parser()
        nested_pydantic_parser()
        multiple_outputs()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
