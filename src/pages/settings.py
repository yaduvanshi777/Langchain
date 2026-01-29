"""
Settings page for API key management and configuration.
"""
import streamlit as st
import os
from pathlib import Path


def show():
    st.title("⚙️ Settings")
    st.markdown("Configure your API keys and application settings.")
    
    st.markdown("---")
    
    # API Keys Section
    st.subheader("🔑 API Keys")
    
    # Check if .env file exists
    env_path = Path(__file__).parent.parent / ".env"
    
    # OpenAI API Key
    st.markdown("### OpenAI API Key")
    st.markdown("Required for most features. Get your key from [OpenAI Platform](https://platform.openai.com/api-keys).")
    
    openai_key = st.text_input(
        "OpenAI API Key",
        type="password",
        value=st.session_state.get("openai_api_key", ""),
        help="Your OpenAI API key (starts with sk-)"
    )
    
    if st.button("Save OpenAI Key", key="save_openai"):
        if openai_key:
            st.session_state["openai_api_key"] = openai_key
            os.environ["OPENAI_API_KEY"] = openai_key
            st.success("✅ OpenAI API key saved for this session!")
            
            # Optionally save to .env file
            if st.checkbox("Save to .env file (persistent)", key="save_env_openai"):
                try:
                    with open(env_path, "a") as f:
                        f.write(f"\nOPENAI_API_KEY={openai_key}\n")
                    st.success("✅ Saved to .env file!")
                except Exception as e:
                    st.error(f"Error saving to .env: {e}")
        else:
            st.warning("Please enter an API key.")
    
    st.markdown("---")
    
    # Anthropic API Key (Optional)
    st.markdown("### Anthropic API Key (Optional)")
    st.markdown("For Claude models. Get your key from [Anthropic Console](https://console.anthropic.com/).")
    
    anthropic_key = st.text_input(
        "Anthropic API Key",
        type="password",
        value=st.session_state.get("anthropic_api_key", ""),
        help="Your Anthropic API key (optional)"
    )
    
    if st.button("Save Anthropic Key", key="save_anthropic"):
        if anthropic_key:
            st.session_state["anthropic_api_key"] = anthropic_key
            os.environ["ANTHROPIC_API_KEY"] = anthropic_key
            st.success("✅ Anthropic API key saved for this session!")
        else:
            st.warning("Please enter an API key.")
    
    st.markdown("---")
    
    # Model Configuration
    st.subheader("🎛️ Model Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        model = st.selectbox(
            "Default Model",
            ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo-preview"],
            index=0,
            help="Select the default OpenAI model to use"
        )
        st.session_state["default_model"] = model
    
    with col2:
        temperature = st.slider(
            "Default Temperature",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1,
            help="Higher values make output more random, lower values more deterministic"
        )
        st.session_state["default_temperature"] = temperature
    
    st.markdown("---")
    
    # Current Configuration
    st.subheader("📊 Current Configuration")
    
    config_data = {
        "OpenAI API Key": "✅ Set" if st.session_state.get("openai_api_key") else "❌ Not Set",
        "Anthropic API Key": "✅ Set" if st.session_state.get("anthropic_api_key") else "❌ Not Set",
        "Default Model": st.session_state.get("default_model", "gpt-3.5-turbo"),
        "Default Temperature": st.session_state.get("default_temperature", 0.7),
    }
    
    for key, value in config_data.items():
        col1, col2 = st.columns([1, 2])
        with col1:
            st.markdown(f"**{key}:**")
        with col2:
            st.markdown(f"{value}")
    
    st.markdown("---")
    
    # Help Section
    with st.expander("ℹ️ Help & Information"):
        st.markdown("""
        ### How to get API Keys
        
        **OpenAI:**
        1. Go to [platform.openai.com](https://platform.openai.com/)
        2. Sign up or log in
        3. Navigate to API Keys section
        4. Create a new secret key
        5. Copy and paste it here
        
        **Anthropic (Optional):**
        1. Go to [console.anthropic.com](https://console.anthropic.com/)
        2. Sign up or log in
        3. Navigate to API Keys
        4. Create a new key
        5. Copy and paste it here
        
        ### Security Notes
        - API keys are stored in session state (temporary)
        - Optionally save to .env file for persistence
        - Never share your API keys
        - .env file is gitignored by default
        
        ### Model Selection
        - **gpt-3.5-turbo**: Fast and cost-effective
        - **gpt-4**: More capable, higher quality
        - **gpt-4-turbo-preview**: Latest GPT-4 with larger context
        
        ### Temperature
        - **0.0-0.3**: Focused and deterministic
        - **0.4-0.7**: Balanced (recommended)
        - **0.8-2.0**: Creative and varied
        """)
    
    # Clear Settings
    st.markdown("---")
    if st.button("🗑️ Clear All Settings", type="secondary"):
        keys_to_clear = ["openai_api_key", "anthropic_api_key", "default_model", "default_temperature"]
        for key in keys_to_clear:
            if key in st.session_state:
                del st.session_state[key]
        st.success("✅ All settings cleared!")
        st.rerun()
