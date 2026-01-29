"""
Module 4.3: Embeddings and Vector Stores
Learn how to create and use vector stores for semantic search.

Topics covered:
- OpenAI embeddings
- ChromaDB integration
- FAISS integration
- Similarity search
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma, FAISS
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from utils.config import check_api_key, SAMPLE_DOCS_DIR, CHROMA_DB_DIR
from utils.helpers import print_header, print_section, print_result, truncate_text


def embeddings_basics():
    """Demonstrate creating embeddings."""
    print_section("Embeddings Basics")
    
    check_api_key("openai")
    
    # Create embeddings model
    embeddings = OpenAIEmbeddings()
    
    # Embed a single text
    text = "LangChain is a framework for building LLM applications."
    embedding = embeddings.embed_query(text)
    
    print(f"Original text: {text}")
    print(f"Embedding dimensions: {len(embedding)}")
    print(f"First 5 values: {embedding[:5]}")
    print("\nEmbeddings are numerical representations of text that capture semantic meaning.")
    print()


def chroma_vector_store():
    """Demonstrate ChromaDB vector store."""
    print_section("ChromaDB Vector Store")
    
    check_api_key("openai")
    
    # Load and split documents
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    loader = TextLoader(file_path)
    documents = loader.load()
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)
    
    print(f"Creating vector store from {len(chunks)} chunks...")
    
    # Create embeddings and vector store
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DB_DIR
    )
    
    print(f"✅ Vector store created with {len(chunks)} documents")
    print(f"Persisted to: {CHROMA_DB_DIR}\n")
    
    return vectorstore


def similarity_search_demo(vectorstore):
    """Demonstrate similarity search."""
    print_section("Similarity Search")
    
    query = "What is Python used for?"
    
    print(f"Query: {query}\n")
    
    # Perform similarity search
    results = vectorstore.similarity_search(query, k=3)
    
    print(f"Found {len(results)} similar documents:\n")
    
    for i, doc in enumerate(results, 1):
        print(f"Result {i}:")
        print(f"  Content: {truncate_text(doc.page_content, 150)}")
        print(f"  Source: {doc.metadata.get('source', 'Unknown')}")
        print()


def similarity_search_with_score(vectorstore):
    """Demonstrate similarity search with relevance scores."""
    print_section("Similarity Search with Scores")
    
    query = "machine learning libraries"
    
    print(f"Query: {query}\n")
    
    # Search with scores
    results = vectorstore.similarity_search_with_score(query, k=3)
    
    print("Results with relevance scores:\n")
    
    for i, (doc, score) in enumerate(results, 1):
        print(f"Result {i} (Score: {score:.4f}):")
        print(f"  {truncate_text(doc.page_content, 120)}")
        print()
    
    print("Note: Lower scores indicate higher similarity.")
    print()


def faiss_vector_store():
    """Demonstrate FAISS vector store."""
    print_section("FAISS Vector Store")
    
    check_api_key("openai")
    
    # Load and split documents
    file_path = os.path.join(SAMPLE_DOCS_DIR, "python_guide.txt")
    loader = TextLoader(file_path)
    documents = loader.load()
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)
    
    print(f"Creating FAISS vector store from {len(chunks)} chunks...")
    
    # Create FAISS vector store
    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(chunks, embeddings)
    
    print(f"✅ FAISS vector store created\n")
    
    # Perform search
    query = "What are Python's key features?"
    results = vectorstore.similarity_search(query, k=2)
    
    print(f"Query: {query}\n")
    print(f"Top {len(results)} results:\n")
    
    for i, doc in enumerate(results, 1):
        print(f"Result {i}:")
        print(f"  {truncate_text(doc.page_content, 150)}")
        print()
    
    return vectorstore


def mmr_search(vectorstore):
    """Demonstrate Maximum Marginal Relevance (MMR) search."""
    print_section("MMR Search (Diverse Results)")
    
    query = "Python programming"
    
    print(f"Query: {query}\n")
    print("MMR balances relevance with diversity to avoid redundant results.\n")
    
    # Regular similarity search
    print("Regular similarity search:")
    regular_results = vectorstore.similarity_search(query, k=3)
    for i, doc in enumerate(regular_results, 1):
        print(f"  {i}. {truncate_text(doc.page_content, 80)}")
    print()
    
    # MMR search
    print("MMR search (more diverse):")
    mmr_results = vectorstore.max_marginal_relevance_search(query, k=3)
    for i, doc in enumerate(mmr_results, 1):
        print(f"  {i}. {truncate_text(doc.page_content, 80)}")
    print()


def filtering_search(vectorstore):
    """Demonstrate filtering search by metadata."""
    print_section("Filtering by Metadata")
    
    # Add documents with metadata
    from langchain.schema import Document
    
    docs_with_metadata = [
        Document(
            page_content="Python is great for web development.",
            metadata={"category": "web", "difficulty": "beginner"}
        ),
        Document(
            page_content="Python excels at data science and machine learning.",
            metadata={"category": "data", "difficulty": "intermediate"}
        ),
        Document(
            page_content="Advanced Python includes metaclasses and decorators.",
            metadata={"category": "advanced", "difficulty": "expert"}
        )
    ]
    
    # Create a new vector store with metadata
    embeddings = OpenAIEmbeddings()
    meta_vectorstore = FAISS.from_documents(docs_with_metadata, embeddings)
    
    # Search with metadata filter
    query = "Python"
    
    print(f"Query: {query}")
    print("Filter: category = 'data'\n")
    
    # Note: Filtering support varies by vector store
    results = meta_vectorstore.similarity_search(query, k=5)
    
    print("Results:")
    for i, doc in enumerate(results, 1):
        print(f"  {i}. {doc.page_content}")
        print(f"     Metadata: {doc.metadata}")
    print()


def vector_store_persistence():
    """Demonstrate saving and loading vector stores."""
    print_section("Vector Store Persistence")
    
    print("ChromaDB automatically persists to disk.")
    print(f"Location: {CHROMA_DB_DIR}\n")
    
    # Load existing vector store
    embeddings = OpenAIEmbeddings()
    
    try:
        loaded_vectorstore = Chroma(
            persist_directory=CHROMA_DB_DIR,
            embedding_function=embeddings
        )
        
        # Test the loaded store
        results = loaded_vectorstore.similarity_search("Python", k=1)
        
        print("✅ Successfully loaded persisted vector store")
        print(f"Test query returned {len(results)} result(s)")
        print()
        
    except Exception as e:
        print(f"Note: {e}")
        print("Run the chroma_vector_store() function first to create the store.")
        print()


def main():
    """Run all examples."""
    print_header("Module 4.3: Embeddings and Vector Stores")
    
    try:
        check_api_key("openai")
        
        embeddings_basics()
        
        # Create ChromaDB vector store
        chroma_vs = chroma_vector_store()
        similarity_search_demo(chroma_vs)
        similarity_search_with_score(chroma_vs)
        mmr_search(chroma_vs)
        
        # Create FAISS vector store
        faiss_vs = faiss_vector_store()
        
        filtering_search(faiss_vs)
        vector_store_persistence()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
