# Sample Documents for RAG Examples

This directory contains sample documents used in the RAG (Retrieval Augmented Generation) examples.

## Files

- **`python_guide.txt`** - A comprehensive guide to Python programming
- **`LEARNING_RESOURCES.md`** - LangChain concepts and best practices

## Usage

These documents are used in:
- `04_rag/01_document_loaders.py` - Loading different document types
- `04_rag/02_text_splitters.py` - Splitting documents into chunks
- `04_rag/03_embeddings_vectorstores.py` - Creating vector stores
- `04_rag/04_retrieval_qa.py` - Question answering over documents

## Adding Your Own Documents

You can add your own documents to this directory:

1. **Text files** (`.txt`) - Plain text documents
2. **Markdown files** (`.md`) - Formatted markdown
3. **PDF files** (`.pdf`) - PDF documents (requires pypdf)
4. **Word documents** (`.docx`) - Word files (requires docx2txt)

Then update the examples to load your documents!
