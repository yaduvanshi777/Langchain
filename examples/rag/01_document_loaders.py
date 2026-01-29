"""
Module 4.1: Document Loaders
Learn how to load documents from various sources.

Topics covered:
- Text file loading
- Directory loading
- Web page loading
- Multiple document formats
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_community.document_loaders import (
    TextLoader,
    DirectoryLoader,
    WebBaseLoader
)
from utils.config import BASE_DIR, SAMPLE_DOCS_DIR
from utils.helpers import print_header, print_section, print_result, truncate_text


def load_text_file():
    """Demonstrate loading a single text file."""
    print_section("Loading Text File")
    
    # Path to sample document
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    
    # Load the document
    loader = TextLoader(file_path)
    documents = loader.load()
    
    print(f"Loaded {len(documents)} document(s)")
    print(f"Document type: {type(documents[0])}")
    print(f"\nMetadata: {documents[0].metadata}")
    print(f"\nContent preview:")
    print(truncate_text(documents[0].page_content, 300))
    print()


def load_directory():
    """Demonstrate loading all files from a directory."""
    print_section("Loading Directory")
    
    # Load all .txt files from sample_docs directory
    loader = DirectoryLoader(
        SAMPLE_DOCS_DIR,
        glob="**/*.txt",
        loader_cls=TextLoader
    )
    
    documents = loader.load()
    
    print(f"Loaded {len(documents)} document(s) from directory")
    
    for i, doc in enumerate(documents, 1):
        print(f"\nDocument {i}:")
        print(f"  Source: {doc.metadata.get('source', 'Unknown')}")
        print(f"  Length: {len(doc.page_content)} characters")
        print(f"  Preview: {truncate_text(doc.page_content, 100)}")
    print()


def load_markdown_files():
    """Demonstrate loading markdown files."""
    print_section("Loading Markdown Files")
    
    # Load all .md files
    loader = DirectoryLoader(
        SAMPLE_DOCS_DIR,
        glob="**/*.md",
        loader_cls=TextLoader
    )
    
    documents = loader.load()
    
    print(f"Loaded {len(documents)} markdown document(s)")
    
    for i, doc in enumerate(documents, 1):
        print(f"\nMarkdown Document {i}:")
        print(f"  Source: {os.path.basename(doc.metadata.get('source', 'Unknown'))}")
        print(f"  Preview: {truncate_text(doc.page_content, 150)}")
    print()


def load_web_page():
    """Demonstrate loading content from a web page."""
    print_section("Loading Web Page")
    
    # Load a web page
    url = "https://python.langchain.com/docs/get_started/introduction"
    
    print(f"Loading content from: {url}")
    print("(This may take a few seconds...)\n")
    
    try:
        loader = WebBaseLoader(url)
        documents = loader.load()
        
        print(f"Loaded {len(documents)} document(s)")
        print(f"Content length: {len(documents[0].page_content)} characters")
        print(f"\nContent preview:")
        print(truncate_text(documents[0].page_content, 300))
        print()
        
    except Exception as e:
        print(f"Error loading web page: {e}")
        print("This is normal if you're offline or the URL is unavailable.")
        print()


def load_multiple_sources():
    """Demonstrate loading from multiple sources."""
    print_section("Loading Multiple Sources")
    
    all_documents = []
    
    # Load text files
    text_loader = DirectoryLoader(
        SAMPLE_DOCS_DIR,
        glob="**/*.txt",
        loader_cls=TextLoader
    )
    all_documents.extend(text_loader.load())
    
    # Load markdown files
    md_loader = DirectoryLoader(
        SAMPLE_DOCS_DIR,
        glob="**/*.md",
        loader_cls=TextLoader
    )
    all_documents.extend(md_loader.load())
    
    print(f"Total documents loaded: {len(all_documents)}")
    print("\nDocument sources:")
    for i, doc in enumerate(all_documents, 1):
        source = os.path.basename(doc.metadata.get('source', 'Unknown'))
        print(f"  {i}. {source} ({len(doc.page_content)} chars)")
    print()


def document_metadata():
    """Demonstrate working with document metadata."""
    print_section("Document Metadata")
    
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    loader = TextLoader(file_path)
    documents = loader.load()
    
    doc = documents[0]
    
    print("Document metadata:")
    for key, value in doc.metadata.items():
        print(f"  {key}: {value}")
    
    # Add custom metadata
    doc.metadata["custom_field"] = "This is custom metadata"
    doc.metadata["category"] = "Programming"
    
    print("\nUpdated metadata:")
    for key, value in doc.metadata.items():
        print(f"  {key}: {value}")
    print()


def lazy_loading():
    """Demonstrate lazy loading for large directories."""
    print_section("Lazy Loading")
    
    print("Lazy loading allows processing documents one at a time,")
    print("which is useful for large directories to save memory.\n")
    
    loader = DirectoryLoader(
        SAMPLE_DOCS_DIR,
        glob="**/*.txt",
        loader_cls=TextLoader
    )
    
    print("Processing documents lazily:")
    for i, doc in enumerate(loader.lazy_load(), 1):
        source = os.path.basename(doc.metadata.get('source', 'Unknown'))
        print(f"  {i}. Processing {source} ({len(doc.page_content)} chars)")
    
    print("\nNote: Each document is loaded and processed one at a time,")
    print("reducing memory usage for large document sets.")
    print()


def main():
    """Run all examples."""
    print_header("Module 4.1: Document Loaders")
    
    try:
        load_text_file()
        load_directory()
        load_markdown_files()
        load_web_page()
        load_multiple_sources()
        document_metadata()
        lazy_loading()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
