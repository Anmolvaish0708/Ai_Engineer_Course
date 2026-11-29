import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

def main():
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model_name = os.getenv("GROQ_MODEL","openai/gpt-oss-20b").strip()
    
    if not api_key:
        sys.exit("Groq Api key is missing.")
    
    if not model_name:
        sys.exit("Groq model name is missing.") 

    prompt_template = ChatPromptTemplate.from_messages([
        ("system","You are a helpful ai assistant"),
        ("human","Explain {topic} in simple, crisp sentence with example atmost 100 words.")
    ])    

    prompt = prompt_template.format_messages(topic = "python variable")

    llm = ChatGroq(model=model_name, api_key=api_key)

    response = llm.invoke(prompt)

    print(f"response: {response.content}")

if __name__ == "__main__":
    main()