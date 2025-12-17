import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# Modern Python 3.14 Type Hinting
def generate_infrastructure_code(user_prompt: str) -> str:
    """
    Uses GenAI to convert natural language into Terraform HCL code.
    """
    if not user_prompt:
        return "# Error: No prompt provided."

    try:
        # Initialize LLM (Using GPT-4o for 2026 standard)
        llm = ChatOpenAI(temperature=0, model="gpt-4o")
        
        prompt_template = ChatPromptTemplate.from_messages([
            ("system", "You are a Senior DevOps Engineer. Write ONLY valid Terraform (HCL) code for AWS. Do not include markdown backticks (```). Do not include explanations. Just the code."),
            ("user", "{request}")
        ])

        chain = prompt_template | llm
        
        # Invoke the chain
        response = chain.invoke({"request": user_prompt})
        
        return response.content.strip()
    
    except Exception as e:
        return f"# Error generating code: {str(e)}"