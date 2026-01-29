# LangChain Streamlit UI

## 🚀 Quick Start

Run the Streamlit application:

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📱 Features

### 1. **Settings** ⚙️
- API key management (OpenAI, Anthropic)
- Model configuration
- Temperature settings
- Session and persistent storage

### 2. **LLM Playground** 🤖
- Direct LLM interaction
- Streaming responses
- Batch processing
- Parameter tuning (temperature, max tokens)
- Token usage tracking

### 3. **Prompt Templates** 📝
- Simple template builder
- Few-shot prompting
- Chat templates
- Variable extraction
- Live preview

### 4. **Chains & LCEL** 🔗
- Simple chain builder
- Sequential chains
- Multi-step workflows
- Visual chain structure

### 5. **Chatbot with Memory** 💬
- Interactive chat interface
- Multiple memory types:
  - Buffer (all messages)
  - Window (last K messages)
  - Summary (condensed history)
- Conversation history viewer
- Example prompts

### 6. **Document Q&A (RAG)** 📚
- File upload (.txt, .md)
- Document processing pipeline
- Vector store creation
- Question answering
- Source citations
- Sample documents included

### 7. **Output Parsers** 🎯
- List parser
- Structured data (Pydantic)
- Multiple schemas (Person, Book, Review)
- JSON output
- Type validation

## 🎨 UI Features

- **Responsive Design**: Works on desktop and mobile
- **Dark/Light Mode**: Streamlit's built-in theme support
- **Tabbed Interface**: Organized content
- **Real-time Feedback**: Loading spinners and status messages
- **Error Handling**: User-friendly error messages
- **Help Sections**: Educational content in each module

## 📖 Usage

### First Time Setup

1. **Start the app**:
   ```bash
   streamlit run app.py
   ```

2. **Go to Settings** (⚙️):
   - Enter your OpenAI API key
   - Click "Save OpenAI Key"
   - Optionally save to .env file

3. **Explore Modules**:
   - Use sidebar navigation
   - Each module has info tabs
   - Try example prompts

### Example Workflows

**LLM Playground:**
1. Select model and temperature
2. Enter your question
3. Click "Send"
4. View response and token usage

**Chatbot:**
1. Choose memory type
2. Start chatting
3. View conversation history
4. Clear when done

**Document Q&A:**
1. Upload documents or use samples
2. Click "Process Documents"
3. Go to "Ask Questions" tab
4. Enter question and get answer with sources

## 🔧 Configuration

### Session State
- API keys stored in session (temporary)
- Settings persist during session
- Chat history maintained per session

### Persistent Storage
- Option to save API keys to .env
- Vector stores cached
- Model preferences saved

## 🎯 Tips

- **Start with Settings**: Set API key first
- **Use Examples**: Each module has example buttons
- **Read Info Tabs**: Learn about each feature
- **Experiment**: Try different parameters
- **Check Sources**: RAG shows source documents

## 🐛 Troubleshooting

**API Key Error:**
- Go to Settings
- Verify API key is correct
- Re-save if needed

**Import Error:**
- Ensure all dependencies installed
- Run: `pip install -r requirements.txt`

**Streamlit Error:**
- Update Streamlit: `pip install --upgrade streamlit`
- Clear cache: `streamlit cache clear`

## 📚 Learn More

Each module includes:
- **Info Tab**: Detailed explanations
- **Examples**: Pre-configured demos
- **Tips**: Best practices
- **Use Cases**: Real-world applications

## 🎨 Customization

### Modify Themes
Edit `.streamlit/config.toml` (create if needed):

```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"
```

### Add New Pages
1. Create new file in `pages/` directory
2. Add `show()` function
3. Import in `app.py`
4. Add to navigation

## 🚀 Deployment

### Local Network
```bash
streamlit run app.py --server.address 0.0.0.0
```

### Streamlit Cloud
1. Push to GitHub
2. Connect to Streamlit Cloud
3. Add secrets (API keys)
4. Deploy

## 📝 Notes

- API keys are required for most features
- Some features use OpenAI embeddings (additional cost)
- Vector stores are created in memory (not persisted in UI)
- Chat history clears on page refresh
