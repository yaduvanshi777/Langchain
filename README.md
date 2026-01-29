# LangChain Learning Platform

A comprehensive, production-ready learning platform for mastering LangChain - from basics to advanced implementations. Features both CLI examples and an interactive Streamlit web interface.

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![LangChain](https://img.shields.io/badge/LangChain-0.1.0-green.svg)](https://python.langchain.com/)

## 🌟 Features

- **15+ CLI Examples** - Hands-on Python scripts covering all major concepts
- **Interactive Web UI** - Streamlit-based interface for visual learning
- **Production-Ready** - Clean architecture, error handling, security best practices
- **Comprehensive Documentation** - Detailed guides and walkthroughs
- **Secure by Default** - API key protection, .gitignore configured

## 🚀 Quick Start

```bash
# Clone the repository
git clone <your-repo-url>
cd Langchain

# Run the setup script
./start.sh
```

The script will:
- Create virtual environment
- Install dependencies
- Set up environment file
- Launch the Streamlit app

## 📚 What You'll Learn

### Core Concepts
- **LLM Integration** - Direct interaction with language models
- **Prompt Engineering** - Template creation and optimization
- **Chains & LCEL** - Workflow composition with modern syntax
- **Memory Systems** - Conversation state management
- **RAG** - Retrieval Augmented Generation for document Q&A
- **Agents & Tools** - Autonomous decision-making systems
- **Output Parsing** - Structured data extraction

### Project Structure

```
langchain-learning/
├── examples/           # CLI learning examples
│   ├── basics/        # LLM, prompts, chains, parsers
│   ├── lcel/          # LangChain Expression Language
│   ├── memory/        # Conversation memory
│   └── rag/           # Document Q&A system
├── src/               # Source code
│   ├── pages/         # Streamlit UI pages
│   └── utils/         # Shared utilities
├── app.py             # Main Streamlit application
├── requirements.txt   # Python dependencies
└── docs/              # Documentation
```

## 🎨 Streamlit Web Interface

Launch the interactive UI:

```bash
streamlit run app.py
```

**Features:**
- 🤖 LLM Playground - Chat with parameter controls
- 📝 Prompt Templates - Visual template builder
- 🔗 Chains & LCEL - Workflow composition
- 💬 Chatbot - Conversational AI with memory
- 📚 Document Q&A - Upload docs and ask questions
- 🎯 Output Parsers - Structured data extraction
- ⚙️ Settings - API key management

## 📖 Documentation

- [Quick Start Guide](QUICKSTART.md) - Get up and running
- [Streamlit UI Guide](STREAMLIT_README.md) - Web interface documentation
- [Security Guide](SECURITY.md) - API key protection
- [Troubleshooting](TROUBLESHOOTING.md) - Common issues and solutions

## 🔑 API Keys

This project requires an OpenAI API key. Get yours at [platform.openai.com](https://platform.openai.com/).

**Important**: Never commit API keys to Git. The `.gitignore` is configured to protect your keys.

```bash
# Copy the template
cp .env.example .env

# Add your key to .env
OPENAI_API_KEY=sk-your-key-here
```

See [SECURITY.md](SECURITY.md) for detailed security practices.

## 🛠️ Installation

### Prerequisites

- Python 3.9 or higher
- pip package manager
- OpenAI API key

### Manual Setup

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env and add your API key

# Run the app
streamlit run app.py
```

## 📝 Usage Examples

### CLI Examples

```bash
# Activate virtual environment
source venv/bin/activate

# Run any example
python examples/basics/01_llm_basics.py
python examples/memory/02_chatbot.py
python examples/rag/04_retrieval_qa.py
```

### Web Interface

```bash
streamlit run app.py
```

Then navigate to `http://localhost:8501`

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [LangChain](https://python.langchain.com/)
- UI powered by [Streamlit](https://streamlit.io/)
- Inspired by the LangChain community

## 📧 Support

For issues and questions:
- Check [Troubleshooting Guide](TROUBLESHOOTING.md)
- Review [Documentation](docs/)
- Open an issue on GitHub

---

**⭐ Star this repo if you find it helpful!**
