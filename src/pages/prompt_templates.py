"""
Prompt Templates page - Create and test prompt templates.
"""
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate, ChatPromptTemplate, FewShotPromptTemplate


def show():
    st.title("📝 Prompt Templates")
    st.markdown("Create reusable prompt templates and experiment with different patterns.")
    
    # Check API key
    if not st.session_state.get("openai_api_key"):
        st.warning("⚠️ Please set your OpenAI API key in the Settings page first!")
        return
    
    st.markdown("---")
    
    # Tabs for different template types
    tab1, tab2, tab3, tab4 = st.tabs([
        "📄 Simple Template",
        "🎯 Few-Shot Template",
        "💬 Chat Template",
        "ℹ️ Info"
    ])
    
    with tab1:
        st.subheader("Simple Prompt Template")
        st.markdown("Create templates with variables that can be filled in dynamically.")
        
        # Template input
        template_text = st.text_area(
            "Template (use {variable_name} for variables):",
            value="Tell me a {adjective} fact about {topic}.",
            height=100
        )
        
        # Extract variables from template
        import re
        variables = re.findall(r'\{(\w+)\}', template_text)
        
        if variables:
            st.markdown("**Variables found:** " + ", ".join(f"`{v}`" for v in variables))
            
            # Input fields for each variable
            variable_values = {}
            cols = st.columns(len(variables))
            
            for i, var in enumerate(variables):
                with cols[i]:
                    variable_values[var] = st.text_input(
                        f"{var}:",
                        value="interesting" if var == "adjective" else "Python"
                    )
            
            # Show formatted prompt
            if st.button("🔍 Preview Prompt", type="primary"):
                try:
                    prompt = PromptTemplate(
                        input_variables=variables,
                        template=template_text
                    )
                    formatted = prompt.format(**variable_values)
                    
                    st.markdown("### Formatted Prompt:")
                    st.info(formatted)
                    
                    # Get LLM response
                    if st.checkbox("Get LLM Response"):
                        try:
                            llm = ChatOpenAI(
                                model=st.session_state.get("default_model", "gpt-3.5-turbo"),
                                temperature=st.session_state.get("default_temperature", 0.7),
                                api_key=st.session_state["openai_api_key"]
                            )
                            
                            with st.spinner("Getting response..."):
                                response = llm.invoke(formatted)
                            
                            st.markdown("### 🤖 Response:")
                            st.success(response.content)
                        
                        except Exception as e:
                            st.error(f"Error: {str(e)}")
                
                except Exception as e:
                    st.error(f"Error creating template: {str(e)}")
    
    with tab2:
        st.subheader("Few-Shot Prompt Template")
        st.markdown("Provide examples to guide the LLM's responses.")
        
        # Number of examples
        num_examples = st.number_input("Number of examples:", 1, 5, 3)
        
        # Collect examples
        examples = []
        for i in range(num_examples):
            with st.expander(f"Example {i+1}"):
                col1, col2 = st.columns(2)
                with col1:
                    input_val = st.text_input(f"Input {i+1}:", value=f"happy" if i == 0 else "")
                with col2:
                    output_val = st.text_input(f"Output {i+1}:", value=f"sad" if i == 0 else "")
                
                if input_val and output_val:
                    examples.append({"input": input_val, "output": output_val})
        
        # Test input
        test_input = st.text_input("Test Input:", value="big")
        
        if st.button("🚀 Generate", type="primary") and examples:
            try:
                # Create few-shot template
                example_template = "Input: {input}\nOutput: {output}"
                
                example_prompt = PromptTemplate(
                    input_variables=["input", "output"],
                    template=example_template
                )
                
                few_shot_prompt = FewShotPromptTemplate(
                    examples=examples,
                    example_prompt=example_prompt,
                    prefix="Given the following examples, provide the output:",
                    suffix="Input: {input}\nOutput:",
                    input_variables=["input"]
                )
                
                formatted = few_shot_prompt.format(input=test_input)
                
                st.markdown("### Formatted Prompt:")
                st.code(formatted)
                
                # Get response
                llm = ChatOpenAI(
                    model=st.session_state.get("default_model", "gpt-3.5-turbo"),
                    temperature=0.3,
                    api_key=st.session_state["openai_api_key"]
                )
                
                with st.spinner("Generating..."):
                    response = llm.invoke(formatted)
                
                st.markdown("### 🤖 Response:")
                st.success(response.content)
            
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with tab3:
        st.subheader("Chat Prompt Template")
        st.markdown("Create structured chat prompts with system and user messages.")
        
        # System message
        system_message = st.text_area(
            "System Message:",
            value="You are a helpful assistant that translates English to French.",
            height=80
        )
        
        # User message template
        user_template = st.text_area(
            "User Message Template:",
            value="Translate this: {text}",
            height=80
        )
        
        # Extract variables
        variables = re.findall(r'\{(\w+)\}', user_template)
        
        # Input for variables
        variable_values = {}
        for var in variables:
            variable_values[var] = st.text_input(
                f"{var}:",
                value="Hello, how are you?"
            )
        
        if st.button("🔍 Generate Chat", type="primary"):
            try:
                chat_template = ChatPromptTemplate.from_messages([
                    ("system", system_message),
                    ("human", user_template)
                ])
                
                messages = chat_template.format_messages(**variable_values)
                
                st.markdown("### Chat Messages:")
                for msg in messages:
                    st.markdown(f"**{msg.type.upper()}:** {msg.content}")
                
                # Get response
                llm = ChatOpenAI(
                    model=st.session_state.get("default_model", "gpt-3.5-turbo"),
                    temperature=0.7,
                    api_key=st.session_state["openai_api_key"]
                )
                
                with st.spinner("Getting response..."):
                    response = llm.invoke(messages)
                
                st.markdown("### 🤖 Response:")
                st.success(response.content)
            
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with tab4:
        st.subheader("ℹ️ About Prompt Templates")
        
        st.markdown("""
        ### What are Prompt Templates?
        Prompt templates are reusable patterns for creating prompts with variables.
        
        ### Types of Templates
        
        **1. Simple Template**
        - Basic template with variables
        - Use `{variable_name}` syntax
        - Good for straightforward prompts
        
        **2. Few-Shot Template**
        - Includes examples to guide the model
        - Better for specific patterns
        - Improves consistency
        
        **3. Chat Template**
        - Structured system + user messages
        - Better control over behavior
        - Recommended for most use cases
        
        ### Best Practices
        
        1. **Be Specific**: Clear instructions get better results
        2. **Use Examples**: Few-shot prompts improve accuracy
        3. **Set Context**: System messages guide behavior
        4. **Test Variations**: Experiment with different phrasings
        5. **Use Variables**: Make templates reusable
        
        ### Example Use Cases
        
        - **Translation**: System role + text variable
        - **Classification**: Few-shot examples + test input
        - **Summarization**: Template with length parameter
        - **Code Generation**: Specific format instructions
        - **Q&A**: Context + question template
        
        ### Tips
        - Start simple, add complexity as needed
        - Use few-shot for consistent formatting
        - Lower temperature for predictable outputs
        - Test with various inputs
        """)
