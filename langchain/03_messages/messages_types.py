import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

def main():
    load_dotenv()

    system_message = SystemMessage(content="You are a helpful Ai assistant. give simple, to the point answer in a single sentence.")

    human_message = HumanMessage(content="Explain python variable with example.")

    print(system_message.type + " : " + system_message.content)
    print(human_message.type + " : " + human_message.content)

    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model_name = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b").strip()

    if not api_key:
        sys.exit("GROQ_API_KEY is missing.")

    if not model_name:
        sys.exit("GROQ_MODEL is missing.")

    llm = ChatGroq(model=model_name, api_key=api_key)    

    ai_message = llm.invoke([system_message, human_message])
    print(ai_message.type + " : " + ai_message.content)

if __name__ == "__main__":
    main()