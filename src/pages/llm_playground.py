"""
LLM Playground page - Direct interaction with language models.
"""
import streamlit as st
from langchain_openai import ChatOpenAI
import os


def show():
    st.title("🤖 LLM Playground")
    st.markdown("Interact directly with language models and experiment with different parameters.")
    
    # Check API key
    if not st.session_state.get("openai_api_key"):
        st.warning("⚠️ Please set your OpenAI API key in the Settings page first!")
        return
    
    st.markdown("---")
    
    # Configuration sidebar
    with st.sidebar:
        st.subheader("⚙️ Model Configuration")
        
        model = st.selectbox(
            "Model",
            ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo-preview"],
            index=0
        )
        
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1,
            help="Higher = more creative, Lower = more focused"
        )
        
        max_tokens = st.number_input(
            "Max Tokens",
            min_value=50,
            max_value=4000,
            value=500,
            step=50,
            help="Maximum length of the response"
        )
        
        streaming = st.checkbox("Enable Streaming", value=False)
    
    # Main content
    tab1, tab2, tab3 = st.tabs(["💬 Chat", "📊 Batch Processing", "ℹ️ Info"])
    
    with tab1:
        st.subheader("Chat with LLM")
        
        # User input
        user_input = st.text_area(
            "Your message:",
            height=100,
            placeholder="Ask me anything..."
        )
        
        col1, col2 = st.columns([1, 4])
        with col1:
            submit = st.button("🚀 Send", type="primary", use_container_width=True)
        with col2:
            clear = st.button("🗑️ Clear", use_container_width=True)
        
        if clear:
            st.session_state.pop("llm_response", None)
            st.rerun()
        
        if submit and user_input:
            try:
                # Initialize LLM
                llm = ChatOpenAI(
                    model=model,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    api_key=st.session_state["openai_api_key"],
                    streaming=streaming
                )
                
                # Get response
                with st.spinner("Thinking..."):
                    if streaming:
                        response_placeholder = st.empty()
                        full_response = ""
                        
                        for chunk in llm.stream(user_input):
                            full_response += chunk.content
                            response_placeholder.markdown(full_response + "▌")
                        
                        response_placeholder.markdown(full_response)
                        st.session_state["llm_response"] = full_response
                    else:
                        response = llm.invoke(user_input)
                        st.session_state["llm_response"] = response.content
                        
                        # Display response
                        st.markdown("### 🤖 Response:")
                        st.markdown(st.session_state["llm_response"])
                
                # Show token usage if available
                if hasattr(response, 'response_metadata'):
                    token_usage = response.response_metadata.get('token_usage', {})
                    if token_usage:
                        st.info(f"""
                        **Token Usage:**
                        - Prompt: {token_usage.get('prompt_tokens', 'N/A')}
                        - Completion: {token_usage.get('completion_tokens', 'N/A')}
                        - Total: {token_usage.get('total_tokens', 'N/A')}
                        """)
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
        
        elif "llm_response" in st.session_state:
            st.markdown("### 🤖 Response:")
            st.markdown(st.session_state["llm_response"])
    
    with tab2:
        st.subheader("Batch Processing")
        st.markdown("Process multiple prompts at once.")
        
        # Batch input
        batch_input = st.text_area(
            "Enter prompts (one per line):",
            height=150,
            placeholder="What is Python?\nWhat is JavaScript?\nWhat is Rust?"
        )
        
        if st.button("🚀 Process Batch", type="primary"):
            if batch_input:
                prompts = [p.strip() for p in batch_input.split("\n") if p.strip()]
                
                if prompts:
                    try:
                        llm = ChatOpenAI(
                            model=model,
                            temperature=temperature,
                            max_tokens=max_tokens,
                            api_key=st.session_state["openai_api_key"]
                        )
                        
                        with st.spinner(f"Processing {len(prompts)} prompts..."):
                            responses = llm.batch(prompts)
                        
                        st.success(f"✅ Processed {len(responses)} prompts!")
                        
                        for i, (prompt, response) in enumerate(zip(prompts, responses), 1):
                            with st.expander(f"Prompt {i}: {prompt[:50]}..."):
                                st.markdown(f"**Prompt:** {prompt}")
                                st.markdown(f"**Response:** {response.content}")
                    
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                else:
                    st.warning("Please enter at least one prompt.")
            else:
                st.warning("Please enter prompts to process.")
    
    with tab3:
        st.subheader("ℹ️ About LLM Playground")
        
        st.markdown("""
        ### What is this?
        The LLM Playground allows you to interact directly with language models and experiment with different parameters.
        
        ### Parameters Explained
        
        **Model:**
        - `gpt-3.5-turbo`: Fast and cost-effective
        - `gpt-4`: More capable, higher quality
        - `gpt-4-turbo-preview`: Latest with larger context
        
        **Temperature (0.0 - 2.0):**
        - **Low (0.0-0.3)**: Focused, deterministic, consistent
        - **Medium (0.4-0.7)**: Balanced (recommended)
        - **High (0.8-2.0)**: Creative, varied, unpredictable
        
        **Max Tokens:**
        - Controls the maximum length of the response
        - 1 token ≈ 4 characters or ¾ of a word
        
        **Streaming:**
        - Shows response as it's generated (like ChatGPT)
        - Better user experience for long responses
        
        ### Use Cases
        - Quick questions and answers
        - Testing different prompts
        - Comparing model outputs
        - Experimenting with parameters
        
        ### Tips
        - Start with lower temperature for factual questions
        - Use higher temperature for creative tasks
        - Enable streaming for better UX
        - Use batch processing for multiple similar queries
        """)
