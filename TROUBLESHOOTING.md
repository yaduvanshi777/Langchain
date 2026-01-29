# 🔧 Troubleshooting Installation

## Issue: faiss-cpu version error

**Error:**
```
ERROR: Could not find a version that satisfies the requirement faiss-cpu==1.7.4
```

**Solution:**
The requirements.txt has been updated to use `faiss-cpu==1.8.0` which is compatible with Python 3.12.

## Issue: streamlit command not found

**Error:**
```
./start.sh: line 78: streamlit: command not found
```

**Solution:**
Dependencies didn't install properly due to the faiss-cpu error. After fixing requirements.txt, reinstall:

```bash
cd /Users/vivekyaduvanshi/Documents/Langchain/Langchain
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Quick Fix - Run These Commands

```bash
cd /Users/vivekyaduvanshi/Documents/Langchain/Langchain

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install all dependencies (this will take a minute)
pip install -r requirements.txt

# Verify streamlit is installed
streamlit --version

# Run the app
streamlit run app.py
```

## Alternative: Install Without FAISS

If you still have issues with faiss-cpu, you can run without it (RAG features will use ChromaDB only):

```bash
# Install without faiss
pip install langchain langchain-openai langchain-anthropic langchain-community chromadb pypdf docx2txt beautifulsoup4 lxml python-dotenv requests tiktoken duckduckgo-search pydantic numpy streamlit
```

## Verify Installation

After installation, check:

```bash
source venv/bin/activate
python3 -c "import streamlit; print('Streamlit:', streamlit.__version__)"
python3 -c "import langchain; print('LangChain:', langchain.__version__)"
```

## Still Having Issues?

Try removing and recreating the virtual environment:

```bash
# Remove old venv
rm -rf venv

# Create new venv
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Run app
streamlit run app.py
```
