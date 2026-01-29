"""
Module 3.2: Interactive Chatbot
Build an interactive chatbot with memory.

Topics covered:
- Interactive CLI chatbot
- Conversation history management
- Multi-turn conversations
- Context preservation
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from utils.config import check_api_key, get_model_config
from utils.helpers import print_header, Colors


class InteractiveChatbot:
    """An interactive chatbot with conversation memory."""
    
    def __init__(self, memory_type="buffer"):
        """
        Initialize the chatbot.
        
        Args:
            memory_type: Type of memory to use ('buffer', 'window', 'summary')
        """
        config = get_model_config("openai")
        self.llm = ChatOpenAI(**config)
        
        # Set up memory based on type
        if memory_type == "buffer":
            self.memory = ConversationBufferMemory()
        elif memory_type == "window":
            from langchain.memory import ConversationBufferWindowMemory
            self.memory = ConversationBufferWindowMemory(k=5)
        elif memory_type == "summary":
            from langchain.memory import ConversationSummaryMemory
            self.memory = ConversationSummaryMemory(llm=self.llm)
        else:
            self.memory = ConversationBufferMemory()
        
        # Create conversation chain
        self.conversation = ConversationChain(
            llm=self.llm,
            memory=self.memory,
            verbose=False
        )
    
    def chat(self, user_input):
        """
        Send a message and get a response.
        
        Args:
            user_input: The user's message
            
        Returns:
            The chatbot's response
        """
        response = self.conversation.predict(input=user_input)
        return response
    
    def get_history(self):
        """Get the conversation history."""
        return self.memory.buffer
    
    def clear_history(self):
        """Clear the conversation history."""
        self.memory.clear()
    
    def run(self):
        """Run the interactive chatbot."""
        print_header("🤖 Interactive Chatbot")
        
        print(f"{Colors.OKCYAN}Welcome! I'm your AI assistant.{Colors.ENDC}")
        print(f"{Colors.WARNING}Commands:{Colors.ENDC}")
        print("  - Type 'quit' or 'exit' to end the conversation")
        print("  - Type 'history' to see conversation history")
        print("  - Type 'clear' to clear conversation history")
        print("  - Type 'help' to see this message again\n")
        
        while True:
            # Get user input
            user_input = input(f"{Colors.OKBLUE}You: {Colors.ENDC}")
            
            # Check for commands
            if user_input.lower() in ['quit', 'exit']:
                print(f"\n{Colors.OKCYAN}Goodbye! Thanks for chatting.{Colors.ENDC}\n")
                break
            
            elif user_input.lower() == 'history':
                print(f"\n{Colors.WARNING}Conversation History:{Colors.ENDC}")
                print(self.get_history())
                print()
                continue
            
            elif user_input.lower() == 'clear':
                self.clear_history()
                print(f"\n{Colors.WARNING}Conversation history cleared.{Colors.ENDC}\n")
                continue
            
            elif user_input.lower() == 'help':
                print(f"\n{Colors.WARNING}Commands:{Colors.ENDC}")
                print("  - Type 'quit' or 'exit' to end the conversation")
                print("  - Type 'history' to see conversation history")
                print("  - Type 'clear' to clear conversation history")
                print("  - Type 'help' to see this message again\n")
                continue
            
            elif not user_input.strip():
                continue
            
            # Get response
            try:
                response = self.chat(user_input)
                print(f"{Colors.OKGREEN}AI: {Colors.ENDC}{response}\n")
            except Exception as e:
                print(f"{Colors.FAIL}Error: {e}{Colors.ENDC}\n")


def demo_conversation():
    """Demonstrate a pre-scripted conversation."""
    print_header("Demo: Pre-scripted Conversation")
    
    chatbot = InteractiveChatbot(memory_type="buffer")
    
    # Simulate a conversation
    conversations = [
        "Hi! My name is David and I'm interested in learning Python.",
        "What are the best resources for beginners?",
        "How long does it typically take to learn?",
        "What's my name?",  # Test memory
        "What was I interested in learning?"  # Test memory
    ]
    
    for user_msg in conversations:
        print(f"{Colors.OKBLUE}User: {Colors.ENDC}{user_msg}")
        response = chatbot.chat(user_msg)
        print(f"{Colors.OKGREEN}AI: {Colors.ENDC}{response}\n")
    
    print(f"{Colors.WARNING}Final conversation history:{Colors.ENDC}")
    print(chatbot.get_history())
    print()


def demo_memory_types():
    """Demonstrate different memory types."""
    print_header("Demo: Different Memory Types")
    
    test_messages = [
        "I love hiking in the mountains.",
        "I also enjoy reading science fiction novels.",
        "My favorite author is Isaac Asimov.",
        "What do you know about my interests?"
    ]
    
    for memory_type in ["buffer", "window"]:
        print(f"\n{Colors.OKCYAN}Testing {memory_type.upper()} memory:{Colors.ENDC}\n")
        
        chatbot = InteractiveChatbot(memory_type=memory_type)
        
        for msg in test_messages:
            print(f"{Colors.OKBLUE}User: {Colors.ENDC}{msg}")
            response = chatbot.chat(msg)
            print(f"{Colors.OKGREEN}AI: {Colors.ENDC}{response}\n")


def main():
    """Run the chatbot."""
    try:
        check_api_key("openai")
        
        # Show demos first
        demo_conversation()
        demo_memory_types()
        
        # Ask if user wants to try interactive mode
        print(f"\n{Colors.OKCYAN}Would you like to try the interactive chatbot? (yes/no){Colors.ENDC}")
        choice = input("> ").strip().lower()
        
        if choice in ['yes', 'y']:
            chatbot = InteractiveChatbot(memory_type="buffer")
            chatbot.run()
        else:
            print(f"\n{Colors.OKCYAN}To run the interactive chatbot later, just run this script again!{Colors.ENDC}\n")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
