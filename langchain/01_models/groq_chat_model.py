import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

def main():
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model_name = os.getenv("GROQ_MODEL","openai/gpt-oss-20b").strip()

    if not api_key:
        sys.exit("Groq Api key is missing.")

    if not model_name:
        sys.exit("Groq model name is missing.")  

    llm = ChatGroq(model=model_name, api_key=api_key, temperature=0.2)

    message = [
        SystemMessage(content="You are a helpful Ai assistant. give simple, to the point answer in a single sentence."),
        HumanMessage(content="Explain python variable with example.")
    ]
    response = llm.invoke(message)      

    print(f"model name: {model_name}")
    print(f"answer: {response.content}")
    print(f"response type: {type(response)}")

if __name__ == "__main__":
    main()