import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, SystemMessage

def main():
    load_dotenv()

    provider = os.getenv("PROVIDER","groq").lower().strip()

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY","").strip()
        model_name = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b").strip()

        if not api_key:
            sys.exit("Groq api key is missing. kindly provide the api key.")

        llm = ChatGroq(model=model_name, api_key=api_key)

    elif provider == "openai":
        api_key = os.getenv("OPENAI_API_KEY","").strip()
        model_name = os.getenv("OPENAI_MODEL").strip()

        if not api_key:
            sys.exit("Openai api key is missing. kindly provide the api key.")

        llm = ChatOpenAI(model=model_name, api_key=api_key) 

    elif provider == "google":
        api_key = os.getenv("GOOGLE_API_KEY","").strip()
        model_name = os.getenv("GOOGLE_MODEL").strip()

        if not api_key:
            sys.exit("Google api key is missing. kindly provide the api key.")

        llm = ChatGoogleGenerativeAI(model=model_name, api_key=api_key) 

    elif provider == "mistralai":
        api_key = os.getenv("MISTRALAI_API_KEY","").strip()
        model_name = os.getenv("MISTRALAI_MODEL").strip()

        if not api_key:
            sys.exit("Mistralai api key is missing. kindly provide the api key.")

        llm = ChatMistralAI(model=model_name, api_key=api_key) 
    else:
        sys.exit("PROVIDER must be one of 'groq', 'openai', 'google', or 'mistralai'.") 

    message = [
        SystemMessage(content="You are a helpful Ai assistant. give simple, to the point answer in a single sentence."),
        HumanMessage(content="Explain python variable with example.")
    ]          

    try:
        response = llm.invoke(message)
        print(f"model name: {model_name}")
        print(f"answer: {response.content}")
    except Exception as e:
        print(f"Error occurred while invoking the model: {e}")


if __name__ == "__main__":
    main()