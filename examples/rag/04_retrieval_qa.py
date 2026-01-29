"""
Module 4.4: Retrieval QA
Build question-answering systems over your documents.

Topics covered:
- RetrievalQA chain
- Question answering with sources
- Custom prompts for QA
- Multi-query retrieval
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from utils.config import check_api_key, get_model_config, SAMPLE_DOCS_DIR, CHROMA_DB_DIR
from utils.helpers import print_header, print_section, print_result


def create_vector_store():
    """Create a vector store from sample documents."""
    print_section("Creating Vector Store")
    
    # Load all documents from sample_docs
    loader = DirectoryLoader(
        SAMPLE_DOCS_DIR,
        glob="**/*.txt",
        loader_cls=TextLoader
    )
    documents = loader.load()
    
    # Split documents
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)
    
    print(f"Loaded {len(documents)} document(s)")
    print(f"Split into {len(chunks)} chunks")
    
    # Create vector store
    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DB_DIR + "_qa"
    )
    
    print(f"✅ Vector store created\n")
    
    return vectorstore


def basic_retrieval_qa(vectorstore):
    """Demonstrate basic retrieval QA."""
    print_section("Basic Retrieval QA")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create RetrievalQA chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",  # "stuff" puts all retrieved docs into prompt
        retriever=vectorstore.as_retriever()
    )
    
    # Ask questions
    questions = [
        "What is Python?",
        "What are Python's key features?",
        "What is Python used for?"
    ]
    
    for question in questions:
        print(f"Q: {question}")
        result = qa_chain.invoke({"query": question})
        print_result("A", result["result"], "green")


def qa_with_sources(vectorstore):
    """Demonstrate QA with source citations."""
    print_section("QA with Source Citations")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create QA chain that returns sources
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(),
        return_source_documents=True
    )
    
    question = "What libraries are mentioned for Python?"
    
    print(f"Q: {question}\n")
    
    result = qa_chain.invoke({"query": question})
    
    print_result("Answer", result["result"], "green")
    
    print("📚 Sources:")
    for i, doc in enumerate(result["source_documents"], 1):
        source = os.path.basename(doc.metadata.get("source", "Unknown"))
        print(f"\n{i}. {source}")
        print(f"   {doc.page_content[:150]}...")
    print()


def custom_prompt_qa(vectorstore):
    """Demonstrate QA with custom prompts."""
    print_section("QA with Custom Prompt")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Create custom prompt template
    prompt_template = """You are a helpful programming tutor. Use the following context to answer the question.
If you don't know the answer, say "I don't have enough information about that."
Always be encouraging and educational in your responses.

Context: {context}

Question: {question}

Helpful Answer:"""
    
    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    
    # Create QA chain with custom prompt
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=vectorstore.as_retriever(),
        chain_type_kwargs={"prompt": PROMPT}
    )
    
    question = "How do I get started with Python?"
    
    print(f"Q: {question}")
    result = qa_chain.invoke({"query": question})
    print_result("A (with custom prompt)", result["result"], "green")


def retriever_configuration(vectorstore):
    """Demonstrate different retriever configurations."""
    print_section("Retriever Configuration")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Configure retriever with specific parameters
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}  # Return top 4 documents
    )
    
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )
    
    question = "What are the best practices for Python?"
    
    print(f"Q: {question}")
    print(f"Retriever config: top 4 documents\n")
    
    result = qa_chain.invoke({"query": question})
    
    print_result("Answer", result["result"], "green")
    print(f"Used {len(result['source_documents'])} source documents")
    print()


def mmr_retriever(vectorstore):
    """Demonstrate MMR (Maximum Marginal Relevance) retriever."""
    print_section("MMR Retriever (Diverse Results)")
    
    config = get_model_config("openai")
    llm = ChatOpenAI(**config)
    
    # Use MMR for more diverse results
    retriever = vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 3, "fetch_k": 10}
    )
    
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )
    
    question = "Tell me about Python"
    
    print(f"Q: {question}")
    print("Using MMR to get diverse, non-redundant results\n")
    
    result = qa_chain.invoke({"query": question})
    
    print_result("Answer", result["result"], "green")
    print(f"Retrieved {len(result['source_documents'])} diverse documents")
    print()


def conversational_retrieval():
    """Demonstrate conversational retrieval with history."""
    print_section("Conversational Retrieval (Preview)")
    
    print("""
🔹 Conversational Retrieval QA allows follow-up questions:

Example conversation:
  User: "What is Python?"
  AI: "Python is a high-level programming language..."
  
  User: "What is it used for?"  ← Understands "it" refers to Python
  AI: "Python is used for web development, data science..."

This requires:
- Conversation history tracking
- Question reformulation based on context
- ConversationalRetrievalChain

See Module 3 (Memory) for conversation management patterns.
""")


def chain_type_comparison():
    """Explain different chain types."""
    print_section("Chain Types Explained")
    
    print("""
📚 RetrievalQA Chain Types:

1. **stuff** (Default)
   - Puts all retrieved documents into the prompt
   - Best for: Small number of documents
   - Pros: Simple, single LLM call
   - Cons: Limited by context window

2. **map_reduce**
   - Processes each document separately, then combines
   - Best for: Many documents
   - Pros: Handles large document sets
   - Cons: Multiple LLM calls (more expensive)

3. **refine**
   - Iteratively refines answer with each document
   - Best for: Building comprehensive answers
   - Pros: Detailed responses
   - Cons: Sequential processing (slower)

4. **map_rerank**
   - Scores each answer and returns the best
   - Best for: When you want the single best answer
   - Pros: Quality filtering
   - Cons: Multiple LLM calls

For most use cases, "stuff" is recommended.
""")


def main():
    """Run all examples."""
    print_header("Module 4.4: Retrieval QA")
    
    try:
        check_api_key("openai")
        
        # Create vector store
        vectorstore = create_vector_store()
        
        # Run examples
        basic_retrieval_qa(vectorstore)
        qa_with_sources(vectorstore)
        custom_prompt_qa(vectorstore)
        retriever_configuration(vectorstore)
        mmr_retriever(vectorstore)
        conversational_retrieval()
        chain_type_comparison()
        
        print_header("✅ All examples completed successfully!", "=")
        
    except ValueError as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease set your OPENAI_API_KEY in the .env file.\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


if __name__ == "__main__":
    main()
