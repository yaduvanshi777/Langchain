"""
Document Q&A page with RAG (Retrieval Augmented Generation).
"""
import streamlit as st
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import RetrievalQA
from langchain.schema import Document
import os
import tempfile


def show():
    st.title("📚 Document Q&A (RAG)")
    st.markdown("Upload documents and ask questions about them using Retrieval Augmented Generation!")
    
    # Check API key
    if not st.session_state.get("openai_api_key"):
        st.warning("⚠️ Please set your OpenAI API key in the Settings page first!")
        return
    
    st.markdown("---")
    
    # Initialize session state
    if "vectorstore" not in st.session_state:
        st.session_state.vectorstore = None
    
    if "qa_chain" not in st.session_state:
        st.session_state.qa_chain = None
    
    # Sidebar configuration
    with st.sidebar:
        st.subheader("⚙️ RAG Configuration")
        
        chunk_size = st.slider(
            "Chunk Size",
            200, 2000, 500, 100,
            help="Size of text chunks for splitting"
        )
        
        chunk_overlap = st.slider(
            "Chunk Overlap",
            0, 200, 50, 10,
            help="Overlap between chunks"
        )
        
        k_documents = st.slider(
            "Documents to Retrieve",
            1, 10, 3,
            help="Number of relevant chunks to retrieve"
        )
        
        model = st.selectbox(
            "Model",
            ["gpt-3.5-turbo", "gpt-4"],
            index=0
        )
        
        show_sources = st.checkbox("Show Source Documents", value=True)
    
    # Main content tabs
    tab1, tab2, tab3 = st.tabs(["📤 Upload Documents", "❓ Ask Questions", "ℹ️ Info"])
    
    with tab1:
        st.subheader("Upload Your Documents")
        
        # File uploader
        uploaded_files = st.file_uploader(
            "Choose text files",
            type=["txt", "md"],
            accept_multiple_files=True,
            help="Upload .txt or .md files"
        )
        
        if uploaded_files:
            st.success(f"✅ {len(uploaded_files)} file(s) uploaded")
            
            for file in uploaded_files:
                st.markdown(f"- {file.name} ({file.size} bytes)")
            
            if st.button("🚀 Process Documents", type="primary"):
                try:
                    with st.spinner("Processing documents..."):
                        # Read uploaded files
                        documents = []
                        for file in uploaded_files:
                            content = file.read().decode("utf-8")
                            doc = Document(
                                page_content=content,
                                metadata={"source": file.name}
                            )
                            documents.append(doc)
                        
                        st.info(f"📄 Loaded {len(documents)} document(s)")
                        
                        # Split documents
                        splitter = RecursiveCharacterTextSplitter(
                            chunk_size=chunk_size,
                            chunk_overlap=chunk_overlap
                        )
                        chunks = splitter.split_documents(documents)
                        
                        st.info(f"✂️ Split into {len(chunks)} chunks")
                        
                        # Create embeddings and vector store
                        embeddings = OpenAIEmbeddings(
                            api_key=st.session_state["openai_api_key"]
                        )
                        
                        vectorstore = Chroma.from_documents(
                            documents=chunks,
                            embedding=embeddings
                        )
                        
                        st.session_state.vectorstore = vectorstore
                        
                        # Create QA chain
                        llm = ChatOpenAI(
                            model=model,
                            temperature=0.3,
                            api_key=st.session_state["openai_api_key"]
                        )
                        
                        qa_chain = RetrievalQA.from_chain_type(
                            llm=llm,
                            chain_type="stuff",
                            retriever=vectorstore.as_retriever(
                                search_kwargs={"k": k_documents}
                            ),
                            return_source_documents=show_sources
                        )
                        
                        st.session_state.qa_chain = qa_chain
                        
                        st.success("✅ Documents processed! Go to 'Ask Questions' tab.")
                
                except Exception as e:
                    st.error(f"Error processing documents: {str(e)}")
        
        else:
            st.info("👆 Upload documents to get started")
            
            # Option to use sample documents
            st.markdown("---")
            st.markdown("### Or Use Sample Documents")
            
            if st.button("📚 Load Sample Documents"):
                try:
                    from utils.config import SAMPLE_DOCS_DIR
                    from langchain_community.document_loaders import DirectoryLoader, TextLoader
                    
                    with st.spinner("Loading sample documents..."):
                        loader = DirectoryLoader(
                            SAMPLE_DOCS_DIR,
                            glob="**/*.txt",
                            loader_cls=TextLoader
                        )
                        documents = loader.load()
                        
                        splitter = RecursiveCharacterTextSplitter(
                            chunk_size=chunk_size,
                            chunk_overlap=chunk_overlap
                        )
                        chunks = splitter.split_documents(documents)
                        
                        embeddings = OpenAIEmbeddings(
                            api_key=st.session_state["openai_api_key"]
                        )
                        
                        vectorstore = Chroma.from_documents(
                            documents=chunks,
                            embedding=embeddings
                        )
                        
                        st.session_state.vectorstore = vectorstore
                        
                        llm = ChatOpenAI(
                            model=model,
                            temperature=0.3,
                            api_key=st.session_state["openai_api_key"]
                        )
                        
                        qa_chain = RetrievalQA.from_chain_type(
                            llm=llm,
                            chain_type="stuff",
                            retriever=vectorstore.as_retriever(
                                search_kwargs={"k": k_documents}
                            ),
                            return_source_documents=show_sources
                        )
                        
                        st.session_state.qa_chain = qa_chain
                        
                        st.success(f"✅ Loaded {len(documents)} sample documents!")
                
                except Exception as e:
                    st.error(f"Error loading sample documents: {str(e)}")
    
    with tab2:
        st.subheader("Ask Questions About Your Documents")
        
        if st.session_state.qa_chain is None:
            st.warning("⚠️ Please upload and process documents first!")
        else:
            # Question input
            question = st.text_input(
                "Your question:",
                placeholder="What is this document about?"
            )
            
            if st.button("🔍 Get Answer", type="primary") and question:
                try:
                    with st.spinner("Searching documents..."):
                        result = st.session_state.qa_chain.invoke({"query": question})
                    
                    # Display answer
                    st.markdown("### 🤖 Answer:")
                    st.markdown(result["result"])
                    
                    # Display sources if enabled
                    if show_sources and "source_documents" in result:
                        st.markdown("---")
                        st.markdown("### 📚 Source Documents:")
                        
                        for i, doc in enumerate(result["source_documents"], 1):
                            with st.expander(f"Source {i}: {doc.metadata.get('source', 'Unknown')}"):
                                st.markdown(doc.page_content)
                
                except Exception as e:
                    st.error(f"Error: {str(e)}")
            
            # Example questions
            st.markdown("---")
            st.markdown("### 💡 Example Questions")
            
            example_questions = [
                "What is Python?",
                "What are the key features mentioned?",
                "What libraries are discussed?"
            ]
            
            cols = st.columns(len(example_questions))
            for i, (col, q) in enumerate(zip(cols, example_questions)):
                with col:
                    if st.button(f"Q{i+1}", use_container_width=True):
                        st.session_state.example_q = q
            
            if "example_q" in st.session_state:
                st.info(f"💡 Try: \"{st.session_state.example_q}\"")
                del st.session_state.example_q
    
    with tab3:
        st.subheader("ℹ️ About RAG")
        
        st.markdown("""
        ### What is RAG?
        **Retrieval Augmented Generation (RAG)** combines information retrieval with LLM generation:
        
        1. **Upload** documents
        2. **Split** into chunks
        3. **Embed** chunks as vectors
        4. **Store** in vector database
        5. **Retrieve** relevant chunks for questions
        6. **Generate** answers using LLM + context
        
        ### How It Works
        
        ```
        Your Question
            ↓
        Vector Search (find relevant chunks)
            ↓
        Retrieved Context + Question
            ↓
        LLM generates answer
            ↓
        Answer with sources
        ```
        
        ### Parameters
        
        **Chunk Size:**
        - Smaller chunks: More precise retrieval
        - Larger chunks: More context per chunk
        - Recommended: 500-1000 characters
        
        **Chunk Overlap:**
        - Prevents information loss at boundaries
        - Recommended: 10-20% of chunk size
        
        **Documents to Retrieve (k):**
        - More documents: More context, higher cost
        - Fewer documents: Faster, cheaper
        - Recommended: 3-5 documents
        
        ### Use Cases
        - Document Q&A
        - Knowledge base search
        - Research assistance
        - Customer support
        - Legal document analysis
        
        ### Tips
        - Use clear, specific questions
        - Adjust chunk size based on document type
        - Enable source documents to verify answers
        - Use lower temperature for factual questions
        """)
