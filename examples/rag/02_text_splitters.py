"""
Module 4.2: Text Splitters
Learn how to split documents into chunks for optimal retrieval.

Topics covered:
- CharacterTextSplitter
- RecursiveCharacterTextSplitter
- TokenTextSplitter
- Splitting strategies
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain.text_splitter import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
    TokenTextSplitter
)
from langchain_community.document_loaders import TextLoader
from utils.config import SAMPLE_DOCS_DIR
from utils.helpers import print_header, print_section, print_result, truncate_text


def character_splitter_demo():
    """Demonstrate CharacterTextSplitter."""
    print_section("CharacterTextSplitter")
    
    # Load a document
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    loader = TextLoader(file_path)
    documents = loader.load()
    
    # Create splitter
    splitter = CharacterTextSplitter(
        separator="\n\n",  # Split on double newlines (paragraphs)
        chunk_size=500,
        chunk_overlap=50,
        length_function=len
    )
    
    # Split the document
    chunks = splitter.split_documents(documents)
    
    print(f"Original document: {len(documents[0].page_content)} characters")
    print(f"Split into: {len(chunks)} chunks")
    print(f"Chunk size: {splitter.chunk_size} characters")
    print(f"Chunk overlap: {splitter.chunk_overlap} characters\n")
    
    # Show first few chunks
    for i, chunk in enumerate(chunks[:3], 1):
        print(f"Chunk {i} ({len(chunk.page_content)} chars):")
        print(truncate_text(chunk.page_content, 150))
        print()


def recursive_splitter_demo():
    """Demonstrate RecursiveCharacterTextSplitter (recommended)."""
    print_section("RecursiveCharacterTextSplitter (Recommended)")
    
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    loader = TextLoader(file_path)
    documents = loader.load()
    
    # Create recursive splitter (tries multiple separators)
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]  # Try these in order
    )
    
    chunks = splitter.split_documents(documents)
    
    print(f"Split into: {len(chunks)} chunks using recursive strategy")
    print("This splitter tries different separators to create natural breaks.\n")
    
    # Show first few chunks
    for i, chunk in enumerate(chunks[:3], 1):
        print(f"Chunk {i} ({len(chunk.page_content)} chars):")
        print(truncate_text(chunk.page_content, 150))
        print()


def token_splitter_demo():
    """Demonstrate TokenTextSplitter."""
    print_section("TokenTextSplitter")
    
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    loader = TextLoader(file_path)
    documents = loader.load()
    
    # Create token-based splitter
    splitter = TokenTextSplitter(
        chunk_size=200,  # 200 tokens per chunk
        chunk_overlap=20
    )
    
    chunks = splitter.split_documents(documents)
    
    print(f"Split into: {len(chunks)} chunks based on tokens")
    print("Token-based splitting is useful for staying within model limits.\n")
    
    # Show first chunk
    print(f"First chunk ({len(chunks[0].page_content)} chars):")
    print(truncate_text(chunks[0].page_content, 200))
    print()


def chunk_size_comparison():
    """Compare different chunk sizes."""
    print_section("Chunk Size Comparison")
    
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    loader = TextLoader(file_path)
    documents = loader.load()
    
    chunk_sizes = [200, 500, 1000]
    
    print("Comparing different chunk sizes:\n")
    
    for size in chunk_sizes:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=size,
            chunk_overlap=50
        )
        chunks = splitter.split_documents(documents)
        
        print(f"Chunk size {size}:")
        print(f"  Number of chunks: {len(chunks)}")
        print(f"  Avg chunk length: {sum(len(c.page_content) for c in chunks) // len(chunks)} chars")
        print()


def overlap_demonstration():
    """Demonstrate the importance of chunk overlap."""
    print_section("Chunk Overlap Demonstration")
    
    text = """This is the first sentence. This is the second sentence. 
This is the third sentence. This is the fourth sentence. 
This is the fifth sentence. This is the sixth sentence."""
    
    print("Original text:")
    print(text)
    print()
    
    # Without overlap
    splitter_no_overlap = CharacterTextSplitter(
        separator=". ",
        chunk_size=60,
        chunk_overlap=0
    )
    chunks_no_overlap = splitter_no_overlap.split_text(text)
    
    print("Without overlap:")
    for i, chunk in enumerate(chunks_no_overlap, 1):
        print(f"  Chunk {i}: {chunk}")
    print()
    
    # With overlap
    splitter_with_overlap = CharacterTextSplitter(
        separator=". ",
        chunk_size=60,
        chunk_overlap=20
    )
    chunks_with_overlap = splitter_with_overlap.split_text(text)
    
    print("With overlap (20 chars):")
    for i, chunk in enumerate(chunks_with_overlap, 1):
        print(f"  Chunk {i}: {chunk}")
    print()
    
    print("Note: Overlap helps maintain context between chunks.")


def metadata_preservation():
    """Demonstrate metadata preservation during splitting."""
    print_section("Metadata Preservation")
    
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    loader = TextLoader(file_path)
    documents = loader.load()
    
    # Add custom metadata
    documents[0].metadata["category"] = "Programming"
    documents[0].metadata["language"] = "Python"
    
    # Split document
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)
    
    print("Original metadata:")
    print(f"  {documents[0].metadata}\n")
    
    print(f"Metadata preserved in all {len(chunks)} chunks:")
    print(f"  Chunk 1 metadata: {chunks[0].metadata}")
    print(f"  Chunk 2 metadata: {chunks[1].metadata}")
    print("\nNote: All chunks inherit the original document's metadata.")
    print()


def best_practices():
    """Display best practices for text splitting."""
    print_section("Best Practices for Text Splitting")
    
    print("""
📚 Best Practices:

1. **Use RecursiveCharacterTextSplitter** for most cases
   - It tries multiple separators to find natural breaks
   - Better preserves semantic meaning

2. **Choose appropriate chunk size**
   - Too small: Loss of context
   - Too large: Less precise retrieval
   - Typical range: 500-1000 characters or 200-400 tokens

3. **Use chunk overlap**
   - Prevents information loss at chunk boundaries
   - Typical overlap: 10-20% of chunk size

4. **Consider your use case**
   - Q&A: Smaller chunks (200-500 chars)
   - Summarization: Larger chunks (1000-2000 chars)
   - Code: Use code-aware splitters

5. **Preserve metadata**
   - Keep source information
   - Add custom metadata for filtering

6. **Test and iterate**
   - Evaluate retrieval quality
   - Adjust parameters based on results
""")


def main():
    """Run all examples."""
    print_header("Module 4.2: Text Splitters")
    
    try:
        character_splitter_demo()
        recursive_splitter_demo()
        token_splitter_demo()
        chunk_size_comparison()
        overlap_demonstration()
        metadata_preservation()
        best_practices()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
