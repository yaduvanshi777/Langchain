"""
Chatbot page with conversation memory.
"""
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory, ConversationBufferWindowMemory, ConversationSummaryMemory
from langchain.chains import ConversationChain


def show():
    st.title("💬 Chatbot with Memory")
    st.markdown("Have a conversation with an AI that remembers your chat history!")
    
    # Check API key
    if not st.session_state.get("openai_api_key"):
        st.warning("⚠️ Please set your OpenAI API key in the Settings page first!")
        return
    
    st.markdown("---")
    
    # Initialize session state for chat history
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []
    
    if "chat_memory" not in st.session_state:
        st.session_state.chat_memory = None
    
    # Sidebar configuration
    with st.sidebar:
        st.subheader("⚙️ Chatbot Configuration")
        
        memory_type = st.selectbox(
            "Memory Type",
            ["Buffer (All Messages)", "Window (Last K)", "Summary"],
            help="Choose how the chatbot remembers conversation"
        )
        
        if memory_type == "Window (Last K)":
            window_size = st.slider("Window Size", 2, 10, 5)
        
        model = st.selectbox(
            "Model",
            ["gpt-3.5-turbo", "gpt-4"],
            index=0
        )
        
        temperature = st.slider(
            "Temperature",
            0.0, 2.0, 0.7, 0.1
        )
        
        st.markdown("---")
        
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.chat_messages = []
            st.session_state.chat_memory = None
            st.rerun()
        
        # Show memory info
        with st.expander("ℹ️ Memory Types"):
            st.markdown("""
            **Buffer (All Messages):**
            - Stores entire conversation
            - Best for short conversations
            - Uses more tokens
            
            **Window (Last K):**
            - Stores last K messages
            - Good for long conversations
            - Saves tokens
            
            **Summary:**
            - Summarizes old messages
            - Best for very long conversations
            - Most token-efficient
            """)
    
    # Initialize memory and conversation chain
    try:
        llm = ChatOpenAI(
            model=model,
            temperature=temperature,
            api_key=st.session_state["openai_api_key"]
        )
        
        # Create memory based on selection
        if st.session_state.chat_memory is None:
            if memory_type == "Buffer (All Messages)":
                st.session_state.chat_memory = ConversationBufferMemory()
            elif memory_type == "Window (Last K)":
                st.session_state.chat_memory = ConversationBufferWindowMemory(k=window_size)
            else:  # Summary
                st.session_state.chat_memory = ConversationSummaryMemory(llm=llm)
        
        conversation = ConversationChain(
            llm=llm,
            memory=st.session_state.chat_memory,
            verbose=False
        )
        
    except Exception as e:
        st.error(f"Error initializing chatbot: {str(e)}")
        return
    
    # Display chat history
    st.subheader("💬 Conversation")
    
    # Chat container
    chat_container = st.container()
    
    with chat_container:
        for message in st.session_state.chat_messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        
        with chat_container:
            with st.chat_message("user"):
                st.markdown(prompt)
        
        # Get AI response
        try:
            with st.spinner("Thinking..."):
                response = conversation.predict(input=prompt)
            
            # Add AI response to chat
            st.session_state.chat_messages.append({"role": "assistant", "content": response})
            
            with chat_container:
                with st.chat_message("assistant"):
                    st.markdown(response)
        
        except Exception as e:
            st.error(f"Error: {str(e)}")
    
    # Show memory buffer
    if st.session_state.chat_messages:
        with st.expander("🧠 View Memory Buffer"):
            st.markdown("**Current Memory:**")
            st.code(st.session_state.chat_memory.buffer)
    
    # Example prompts
    st.markdown("---")
    st.subheader("💡 Try These Examples")
    
    col1, col2, col3 = st.columns(3)
    
    example_prompts = [
        "Hi! My name is Alice and I love Python programming.",
        "What's my name?",
        "What do I love?"
    ]
    
    with col1:
        if st.button("Example 1: Introduce yourself", use_container_width=True):
            st.session_state.example_prompt = example_prompts[0]
    
    with col2:
        if st.button("Example 2: Ask about name", use_container_width=True):
            st.session_state.example_prompt = example_prompts[1]
    
    with col3:
        if st.button("Example 3: Ask about interests", use_container_width=True):
            st.session_state.example_prompt = example_prompts[2]
    
    if "example_prompt" in st.session_state:
        st.info(f"💡 Try asking: \"{st.session_state.example_prompt}\"")
        del st.session_state.example_prompt
