"""
Chains & LCEL page - Build and test chain compositions.
"""
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnablePassthrough, RunnableLambda


def show():
    st.title("🔗 Chains & LCEL")
    st.markdown("Build complex workflows by chaining LLM calls using LangChain Expression Language.")
    
    # Check API key
    if not st.session_state.get("openai_api_key"):
        st.warning("⚠️ Please set your OpenAI API key in the Settings page first!")
        return
    
    st.markdown("---")
    
    # Tabs
    tab1, tab2, tab3 = st.tabs(["🔗 Simple Chain", "⚡ Sequential Chain", "ℹ️ Info"])
    
    with tab1:
        st.subheader("Simple Chain")
        st.markdown("Create a basic chain: Prompt → LLM → Parser")
        
        # Chain configuration
        col1, col2 = st.columns(2)
        
        with col1:
            prompt_template = st.text_area(
                "Prompt Template:",
                value="Tell me about {topic}",
                height=100
            )
        
        with col2:
            topic = st.text_input("Topic:", value="Python programming")
        
        if st.button("🚀 Run Chain", type="primary"):
            try:
                llm = ChatOpenAI(
                    model=st.session_state.get("default_model", "gpt-3.5-turbo"),
                    temperature=st.session_state.get("default_temperature", 0.7),
                    api_key=st.session_state["openai_api_key"]
                )
                
                # Build chain
                prompt = ChatPromptTemplate.from_template(prompt_template)
                chain = prompt | llm | StrOutputParser()
                
                # Show chain structure
                st.markdown("### Chain Structure:")
                st.code("prompt | llm | parser")
                
                # Execute chain
                with st.spinner("Running chain..."):
                    result = chain.invoke({"topic": topic})
                
                st.markdown("### 🤖 Result:")
                st.success(result)
            
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with tab2:
        st.subheader("Sequential Chain")
        st.markdown("Chain multiple steps together for complex workflows.")
        
        st.markdown("**Example: Topic → Paragraph → Summary**")
        
        category = st.selectbox(
            "Category:",
            ["science", "technology", "history", "art"]
        )
        
        if st.button("🚀 Run Sequential Chain", type="primary"):
            try:
                llm = ChatOpenAI(
                    model=st.session_state.get("default_model", "gpt-3.5-turbo"),
                    temperature=0.7,
                    api_key=st.session_state["openai_api_key"]
                )
                
                # Step 1: Generate topic
                st.markdown("### Step 1: Generate Topic")
                topic_prompt = ChatPromptTemplate.from_template(
                    "Suggest a random {category} topic in 2-3 words."
                )
                topic_chain = topic_prompt | llm | StrOutputParser()
                
                with st.spinner("Generating topic..."):
                    topic = topic_chain.invoke({"category": category})
                
                st.info(f"📌 Topic: {topic}")
                
                # Step 2: Write paragraph
                st.markdown("### Step 2: Write Paragraph")
                writing_prompt = ChatPromptTemplate.from_template(
                    "Write a short paragraph about: {topic}"
                )
                writing_chain = writing_prompt | llm | StrOutputParser()
                
                with st.spinner("Writing paragraph..."):
                    paragraph = writing_chain.invoke({"topic": topic})
                
                st.info(f"📝 Paragraph:\n\n{paragraph}")
                
                # Step 3: Summarize
                st.markdown("### Step 3: Summarize")
                summary_prompt = ChatPromptTemplate.from_template(
                    "Summarize this in one sentence: {text}"
                )
                summary_chain = summary_prompt | llm | StrOutputParser()
                
                with st.spinner("Summarizing..."):
                    summary = summary_chain.invoke({"text": paragraph})
                
                st.success(f"✨ Summary: {summary}")
            
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with tab3:
        st.subheader("ℹ️ About Chains & LCEL")
        
        st.markdown("""
        ### What is LCEL?
        **LangChain Expression Language (LCEL)** is a modern way to compose chains using the pipe operator (`|`).
        
        ### Basic Chain Structure
        
        ```python
        chain = prompt | llm | output_parser
        ```
        
        This is equivalent to:
        1. Format the prompt
        2. Send to LLM
        3. Parse the output
        
        ### Benefits of LCEL
        
        - **Readable**: Clear, linear flow
        - **Composable**: Easy to combine chains
        - **Streaming**: Built-in streaming support
        - **Async**: Native async support
        - **Parallel**: Run chains in parallel
        
        ### Common Patterns
        
        **Simple Chain:**
        ```python
        prompt | llm | parser
        ```
        
        **Sequential Chain:**
        ```python
        chain1 = prompt1 | llm | parser
        chain2 = prompt2 | llm | parser
        result1 = chain1.invoke(input)
        result2 = chain2.invoke({"input": result1})
        ```
        
        **Parallel Chain:**
        ```python
        parallel = RunnableParallel(
            chain1=prompt1 | llm,
            chain2=prompt2 | llm
        )
        ```
        
        ### Use Cases
        
        - **Data Processing**: Transform → Analyze → Summarize
        - **Multi-Step Reasoning**: Question → Research → Answer
        - **Content Generation**: Topic → Outline → Article
        - **Analysis Pipeline**: Extract → Classify → Report
        
        ### Tips
        
        - Start simple, add complexity gradually
        - Use meaningful variable names
        - Test each step independently
        - Monitor token usage in long chains
        - Consider caching for expensive operations
        """)
