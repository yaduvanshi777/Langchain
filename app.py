"""
LangChain Learning Application - Streamlit UI
Main application file with navigation to all modules.
"""
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="LangChain Learning App",
    page_icon="🦜",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .module-card {
        padding: 1.5rem;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3rem;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown('<div class="main-header">🦜 LangChain Learning Application</div>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar navigation
st.sidebar.title("📚 Navigation")
st.sidebar.markdown("Select a module to explore:")

page = st.sidebar.radio(
    "Choose Module:",
    [
        "🏠 Home",
        "🤖 LLM Playground",
        "📝 Prompt Templates",
        "🔗 Chains & LCEL",
        "💬 Chatbot with Memory",
        "📚 Document Q&A (RAG)",
        "🎯 Output Parsers",
        "⚙️ Settings"
    ]
)

# Home page
if page == "🏠 Home":
    st.title("Welcome to LangChain Learning! 🚀")
    
    st.markdown("""
    This interactive application helps you learn and experiment with **LangChain** - 
    a powerful framework for building LLM applications.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.subheader("📖 What You'll Learn")
        st.markdown("""
        - **LLM Integration** - Direct interaction with language models
        - **Prompt Engineering** - Create effective prompts
        - **Chains** - Compose complex workflows
        - **Memory** - Build stateful chatbots
        - **RAG** - Question answering over documents
        - **Output Parsing** - Extract structured data
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="module-card">', unsafe_allow_html=True)
        st.subheader("🎯 Quick Start")
        st.markdown("""
        1. **Set API Key** - Go to Settings and add your OpenAI API key
        2. **Explore Modules** - Use the sidebar to navigate
        3. **Experiment** - Try different parameters and inputs
        4. **Learn** - Each module has explanations and examples
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("📚 Available Modules")
    
    modules = [
        {
            "icon": "🤖",
            "name": "LLM Playground",
            "description": "Interact directly with language models. Experiment with temperature, streaming, and batch processing."
        },
        {
            "icon": "📝",
            "name": "Prompt Templates",
            "description": "Create reusable prompt templates. Learn few-shot prompting and template composition."
        },
        {
            "icon": "🔗",
            "name": "Chains & LCEL",
            "description": "Build complex workflows by chaining LLM calls. Master LangChain Expression Language."
        },
        {
            "icon": "💬",
            "name": "Chatbot with Memory",
            "description": "Create conversational AI with different memory types. Build context-aware chatbots."
        },
        {
            "icon": "📚",
            "name": "Document Q&A (RAG)",
            "description": "Upload documents and ask questions. Learn Retrieval Augmented Generation."
        },
        {
            "icon": "🎯",
            "name": "Output Parsers",
            "description": "Extract structured data from LLM outputs. Use Pydantic models and JSON parsing."
        }
    ]
    
    for i in range(0, len(modules), 2):
        col1, col2 = st.columns(2)
        
        with col1:
            if i < len(modules):
                module = modules[i]
                st.markdown(f"""
                <div class="module-card">
                    <h3>{module['icon']} {module['name']}</h3>
                    <p>{module['description']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            if i + 1 < len(modules):
                module = modules[i + 1]
                st.markdown(f"""
                <div class="module-card">
                    <h3>{module['icon']} {module['name']}</h3>
                    <p>{module['description']}</p>
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.info("💡 **Tip**: Make sure to set your OpenAI API key in the Settings page before using the modules!")

# LLM Playground
elif page == "🤖 LLM Playground":
    from src.pages import llm_playground
    llm_playground.show()

# Prompt Templates
elif page == "📝 Prompt Templates":
    from src.pages import prompt_templates
    prompt_templates.show()

# Chains & LCEL
elif page == "🔗 Chains & LCEL":
    from src.pages import chains_lcel
    chains_lcel.show()

# Chatbot
elif page == "💬 Chatbot with Memory":
    from src.pages import chatbot
    chatbot.show()

# Document Q&A
elif page == "📚 Document Q&A (RAG)":
    from src.pages import document_qa
    document_qa.show()

# Output Parsers
elif page == "🎯 Output Parsers":
    from src.pages import output_parsers
    output_parsers.show()

# Settings
elif page == "⚙️ Settings":
    from src.pages import settings
    settings.show()

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("""
<div style='text-align: center; color: #666; font-size: 0.8rem;'>
    <p>Built with LangChain & Streamlit</p>
    <p>🦜 Happy Learning!</p>
</div>
""", unsafe_allow_html=True)
