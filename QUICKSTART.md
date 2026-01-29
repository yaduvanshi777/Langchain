# 🚀 Quick Start Guide

## Option 1: Automated Setup (Recommended)

Run the quick start script:

```bash
cd /Users/vivekyaduvanshi/Documents/Langchain/Langchain
./start.sh
```

This will:
- ✅ Check Python installation
- ✅ Create virtual environment
- ✅ Install all dependencies
- ✅ Create .env file
- ✅ Launch Streamlit app

## Option 2: Manual Setup

### Step 1: Create Virtual Environment

```bash
cd /Users/vivekyaduvanshi/Documents/Langchain/Langchain
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 3: Configure API Key

```bash
# Copy the template
cp .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-key-here
```

You can edit `.env` with any text editor:
```bash
nano .env
# or
open -e .env
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

## What Happens Next?

1. **Browser Opens**: Streamlit will open `http://localhost:8501` in your browser
2. **First Time**: Go to **Settings** page (⚙️) in the sidebar
3. **Add API Key**: Enter your OpenAI API key and click "Save"
4. **Start Exploring**: Navigate to any module using the sidebar

## Available Modules

- 🤖 **LLM Playground** - Chat with AI models
- 📝 **Prompt Templates** - Build reusable templates
- 🔗 **Chains & LCEL** - Create workflows
- 💬 **Chatbot** - Conversational AI with memory
- 📚 **Document Q&A** - Upload docs and ask questions
- 🎯 **Output Parsers** - Extract structured data

## Troubleshooting

### "Command not found: streamlit"

Make sure you activated the virtual environment:
```bash
source venv/bin/activate
```

Then reinstall:
```bash
pip install -r requirements.txt
```

### "API key not found"

1. Go to Settings page in the UI
2. Enter your OpenAI API key
3. Click "Save OpenAI Key"

Or edit `.env` file:
```bash
nano .env
# Add: OPENAI_API_KEY=sk-your-key-here
```

### Port already in use

If port 8501 is busy, use a different port:
```bash
streamlit run app.py --server.port 8502
```

## Stopping the Application

Press `Ctrl+C` in the terminal where Streamlit is running.

## Running CLI Examples

You can also run individual Python examples:

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Run any example
python3 01_basics/01_llm_basics.py
python3 03_memory/02_chatbot.py
python3 04_rag/04_retrieval_qa.py
```

## Getting Your OpenAI API Key

1. Go to [platform.openai.com](https://platform.openai.com/)
2. Sign up or log in
3. Navigate to **API Keys** section
4. Click **Create new secret key**
5. Copy the key (starts with `sk-`)
6. Add it to `.env` file or Settings page in the UI

## Next Steps

1. ✅ Launch the app
2. ✅ Add your API key in Settings
3. ✅ Try the LLM Playground
4. ✅ Explore other modules
5. ✅ Check the Info tabs for learning content

## Need Help?

- Check `STREAMLIT_README.md` for detailed UI documentation
- Check `README.md` for complete project documentation
- Check `walkthrough.md` in the artifacts folder for comprehensive guide

---

**Ready to start? Run:**
```bash
./start.sh
```

Or manually:
```bash
source venv/bin/activate
streamlit run app.py
```
