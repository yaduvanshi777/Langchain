"""
Module 3.1: Conversation Memory
Learn how to add memory to LLM conversations.

Topics covered:
- ConversationBufferMemory
- ConversationBufferWindowMemory
- ConversationSummaryMemory
- ConversationKGMemory (Knowledge Graph)
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI
from langchain.memory import (
    ConversationBufferMemory,
    ConversationBufferWindowMemory,
    ConversationSummaryMemory,
    ConversationKGMemory
)
from langchain.chains import ConversationChain
from utils.config import check_api_key, get_model_config
from utils.helpers import print_header, print_section, print_result


def buffer_memory_demo():
    """Demonstrate ConversationBufferMemory - stores all messages."""
    print_section("ConversationBufferMemory")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create memory
    memory = ConversationBufferMemory()
    
    # Create conversation chain
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=False
    )
    
    # Have a conversation
    print("🔹 Conversation with full memory:\n")
    
    response1 = conversation.predict(input="Hi, my name is Alice.")
    print(f"User: Hi, my name is Alice.")
    print(f"AI: {response1}\n")
    
    response2 = conversation.predict(input="I'm learning about LangChain.")
    print(f"User: I'm learning about LangChain.")
    print(f"AI: {response2}\n")
    
    response3 = conversation.predict(input="What's my name?")
    print(f"User: What's my name?")
    print(f"AI: {response3}\n")
    
    # Show memory contents
    print_result("Memory Contents", memory.buffer, "blue")


def window_memory_demo():
    """Demonstrate ConversationBufferWindowMemory - stores last K messages."""
    print_section("ConversationBufferWindowMemory")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create memory with window of 2 interactions
    memory = ConversationBufferWindowMemory(k=2)
    
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=False
    )
    
    print("🔹 Conversation with window memory (k=2):\n")
    
    # First interaction
    response1 = conversation.predict(input="My favorite color is blue.")
    print(f"User: My favorite color is blue.")
    print(f"AI: {response1}\n")
    
    # Second interaction
    response2 = conversation.predict(input="I like pizza.")
    print(f"User: I like pizza.")
    print(f"AI: {response2}\n")
    
    # Third interaction (first one should be forgotten)
    response3 = conversation.predict(input="What's my favorite color?")
    print(f"User: What's my favorite color?")
    print(f"AI: {response3}\n")
    
    print("Note: With k=2, only the last 2 interactions are remembered.")
    print("The AI might not remember the favorite color if it's outside the window.")


def summary_memory_demo():
    """Demonstrate ConversationSummaryMemory - summarizes conversation."""
    print_section("ConversationSummaryMemory")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create summary memory
    memory = ConversationSummaryMemory(llm=llm)
    
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=False
    )
    
    print("🔹 Conversation with summary memory:\n")
    
    response1 = conversation.predict(
        input="I'm a software engineer working on a machine learning project."
    )
    print(f"User: I'm a software engineer working on a machine learning project.")
    print(f"AI: {response1}\n")
    
    response2 = conversation.predict(
        input="The project involves natural language processing."
    )
    print(f"User: The project involves natural language processing.")
    print(f"AI: {response2}\n")
    
    response3 = conversation.predict(
        input="What do you know about me?"
    )
    print(f"User: What do you know about me?")
    print(f"AI: {response3}\n")
    
    # Show summary
    print_result("Conversation Summary", memory.buffer, "blue")


def kg_memory_demo():
    """Demonstrate ConversationKGMemory - knowledge graph memory."""
    print_section("ConversationKGMemory (Knowledge Graph)")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create knowledge graph memory
    memory = ConversationKGMemory(llm=llm)
    
    conversation = ConversationChain(
        llm=llm,
        memory=memory,
        verbose=False
    )
    
    print("🔹 Conversation with knowledge graph memory:\n")
    
    response1 = conversation.predict(
        input="Alice works at TechCorp as a data scientist."
    )
    print(f"User: Alice works at TechCorp as a data scientist.")
    print(f"AI: {response1}\n")
    
    response2 = conversation.predict(
        input="Bob is Alice's manager."
    )
    print(f"User: Bob is Alice's manager.")
    print(f"AI: {response2}\n")
    
    response3 = conversation.predict(
        input="What do you know about Alice?"
    )
    print(f"User: What do you know about Alice?")
    print(f"AI: {response3}\n")
    
    # Show knowledge graph
    print("🔹 Knowledge Graph:")
    print(f"  {memory.kg}")


def memory_with_lcel():
    """Demonstrate using memory with LCEL chains."""
    print_section("Memory with LCEL")
    
    from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
    from langchain.schema.output_parser import StrOutputParser
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create memory
    memory = ConversationBufferMemory(return_messages=True)
    
    # Create prompt with memory placeholder
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}")
    ])
    
    # Create chain
    chain = prompt | llm | StrOutputParser()
    
    print("🔹 LCEL chain with memory:\n")
    
    # First message
    result1 = chain.invoke({
        "history": memory.chat_memory.messages,
        "input": "My name is Charlie."
    })
    print(f"User: My name is Charlie.")
    print(f"AI: {result1}\n")
    
    # Save to memory
    memory.chat_memory.add_user_message("My name is Charlie.")
    memory.chat_memory.add_ai_message(result1)
    
    # Second message
    result2 = chain.invoke({
        "history": memory.chat_memory.messages,
        "input": "What's my name?"
    })
    print(f"User: What's my name?")
    print(f"AI: {result2}\n")


def custom_memory_demo():
    """Demonstrate custom memory configuration."""
    print_section("Custom Memory Configuration")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create memory with custom keys
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        input_key="user_input",
        output_key="ai_response",
        return_messages=True
    )
    
    print("🔹 Custom memory keys:")
    print(f"  Memory key: {memory.memory_key}")
    print(f"  Input key: {memory.input_key}")
    print(f"  Output key: {memory.output_key}")
    print()
    
    # Manually add messages
    memory.save_context(
        {"user_input": "Hello!"},
        {"ai_response": "Hi there! How can I help you?"}
    )
    
    memory.save_context(
        {"user_input": "Tell me about Python."},
        {"ai_response": "Python is a high-level programming language..."}
    )
    
    # Load memory
    loaded_memory = memory.load_memory_variables({})
    print_result("Loaded Memory", str(loaded_memory), "blue")


def main():
    """Run all examples."""
    print_header("Module 3.1: Conversation Memory")
    
    try:
        check_api_key("openai")
        
        buffer_memory_demo()
        window_memory_demo()
        summary_memory_demo()
        kg_memory_demo()
        memory_with_lcel()
        custom_memory_demo()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
