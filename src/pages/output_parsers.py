"""
Output Parsers page - Extract structured data from LLM outputs.
"""
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser, CommaSeparatedListOutputParser
from pydantic import BaseModel, Field
from typing import List


def show():
    st.title("🎯 Output Parsers")
    st.markdown("Extract structured data from LLM outputs using parsers.")
    
    # Check API key
    if not st.session_state.get("openai_api_key"):
        st.warning("⚠️ Please set your OpenAI API key in the Settings page first!")
        return
    
    st.markdown("---")
    
    # Tabs
    tab1, tab2, tab3 = st.tabs(["📋 List Parser", "📊 Structured Parser", "ℹ️ Info"])
    
    with tab1:
        st.subheader("Comma-Separated List Parser")
        st.markdown("Parse LLM output into a list of items.")
        
        # Input
        prompt_text = st.text_input(
            "What to list:",
            value="5 programming languages"
        )
        
        if st.button("🚀 Generate List", type="primary"):
            try:
                llm = ChatOpenAI(
                    model=st.session_state.get("default_model", "gpt-3.5-turbo"),
                    temperature=0.7,
                    api_key=st.session_state["openai_api_key"]
                )
                
                # Create parser
                parser = CommaSeparatedListOutputParser()
                
                # Create prompt
                prompt = ChatPromptTemplate.from_template(
                    """List {text}.

{format_instructions}"""
                )
                
                # Build chain
                chain = prompt | llm | parser
                
                # Execute
                with st.spinner("Generating..."):
                    result = chain.invoke({
                        "text": prompt_text,
                        "format_instructions": parser.get_format_instructions()
                    })
                
                st.markdown("### 📋 Parsed List:")
                st.markdown(f"**Type:** `{type(result).__name__}`")
                
                for i, item in enumerate(result, 1):
                    st.markdown(f"{i}. {item}")
            
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with tab2:
        st.subheader("Structured Data Parser (Pydantic)")
        st.markdown("Extract structured data with specific fields.")
        
        # Predefined schemas
        schema_type = st.selectbox(
            "Data Schema:",
            ["Person Profile", "Book Information", "Product Review"]
        )
        
        if schema_type == "Person Profile":
            class Person(BaseModel):
                name: str = Field(description="Person's name")
                age: int = Field(description="Person's age")
                occupation: str = Field(description="Person's occupation")
                hobbies: List[str] = Field(description="List of hobbies")
            
            schema = Person
            prompt_text = "Generate a fictional person profile for a software engineer."
        
        elif schema_type == "Book Information":
            class Book(BaseModel):
                title: str = Field(description="Book title")
                author: str = Field(description="Author name")
                genre: str = Field(description="Book genre")
                year: int = Field(description="Publication year")
                summary: str = Field(description="Brief summary")
            
            schema = Book
            prompt_text = "Provide information about a famous science fiction book."
        
        else:  # Product Review
            class Review(BaseModel):
                product: str = Field(description="Product name")
                rating: int = Field(description="Rating from 1-5")
                pros: List[str] = Field(description="List of pros")
                cons: List[str] = Field(description="List of cons")
                recommendation: str = Field(description="Would you recommend? (Yes/No)")
            
            schema = Review
            prompt_text = "Write a review for a laptop computer."
        
        # Custom prompt option
        custom_prompt = st.text_area(
            "Custom Prompt (optional):",
            value=prompt_text,
            height=80
        )
        
        if st.button("🚀 Generate Structured Data", type="primary"):
            try:
                llm = ChatOpenAI(
                    model=st.session_state.get("default_model", "gpt-3.5-turbo"),
                    temperature=0.7,
                    api_key=st.session_state["openai_api_key"]
                )
                
                # Create parser
                parser = PydanticOutputParser(pydantic_object=schema)
                
                # Create prompt
                prompt = ChatPromptTemplate.from_template(
                    """{query}

{format_instructions}"""
                )
                
                # Build chain
                chain = prompt | llm | parser
                
                # Execute
                with st.spinner("Generating..."):
                    result = chain.invoke({
                        "query": custom_prompt,
                        "format_instructions": parser.get_format_instructions()
                    })
                
                st.markdown("### 📊 Parsed Data:")
                st.markdown(f"**Type:** `{type(result).__name__}`")
                
                # Display as JSON
                st.json(result.dict())
                
                # Display as table for better readability
                st.markdown("### 📋 Formatted View:")
                for key, value in result.dict().items():
                    if isinstance(value, list):
                        st.markdown(f"**{key.title()}:**")
                        for item in value:
                            st.markdown(f"  - {item}")
                    else:
                        st.markdown(f"**{key.title()}:** {value}")
            
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with tab3:
        st.subheader("ℹ️ About Output Parsers")
        
        st.markdown("""
        ### What are Output Parsers?
        Output parsers convert LLM text outputs into structured data formats.
        
        ### Types of Parsers
        
        **1. String Parser**
        - Returns plain text
        - Simplest option
        - Use when structure not needed
        
        **2. List Parser**
        - Parses comma-separated lists
        - Returns Python list
        - Good for enumerations
        
        **3. JSON Parser**
        - Parses JSON output
        - Returns dictionary
        - Flexible structure
        
        **4. Pydantic Parser**
        - Uses Pydantic models
        - Type validation
        - Best for complex structures
        
        ### Benefits
        
        - **Type Safety**: Validated data types
        - **Structure**: Consistent output format
        - **Validation**: Automatic error checking
        - **Integration**: Easy to use in code
        
        ### When to Use
        
        **List Parser:**
        - Simple enumerations
        - Tags or categories
        - Quick lists
        
        **Pydantic Parser:**
        - Complex data structures
        - Multiple fields
        - Type validation needed
        - Production applications
        
        ### Example Use Cases
        
        - **Data Extraction**: Extract entities from text
        - **Form Filling**: Generate structured forms
        - **API Responses**: Format for APIs
        - **Database Inserts**: Prepare data for DB
        - **Classification**: Structured classification results
        
        ### Best Practices
        
        1. **Clear Instructions**: Tell LLM the expected format
        2. **Use Format Instructions**: Include parser.get_format_instructions()
        3. **Validate Output**: Check parsed data
        4. **Handle Errors**: LLMs may not always follow format
        5. **Lower Temperature**: More consistent formatting
        
        ### Tips
        
        - Use Pydantic for production code
        - Test with various inputs
        - Provide examples in prompt
        - Use lower temperature (0.1-0.3) for consistency
        - Add retry logic for parsing failures
        """)
