import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

def main():
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model_name = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b").strip()
    
    if not api_key:
        sys.exit("GROQ_API_KEY is missing.")
    
    if not model_name:
        sys.exit("GROQ_MODEL is missing.")

    chat_history = []

    prompt_template = ChatPromptTemplate([
        ("system","You are a helpful ai assistant."),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human","{question}")
    ])  

    llm = ChatGroq(model=model_name,api_key=api_key)
    
    while True:
        question = input("You: ")

        if not question.strip():
            print("Kindly provide the question") 
            continue

        if question.lower().strip() in ["exit","bye","quit"]:
            print("Good Bye!")
            break


        prompt = prompt_template.format_messages(
            chat_history=chat_history,
            question=question
        )

        try:
            response = llm.invoke(prompt)
        except Exception as err:
            print(f"failed to generate the response: {err}")   

        chat_history.append(HumanMessage(content=question))
        chat_history.append(AIMessage(content=response.content))
        
        print("chat history: \n")
        for message in chat_history:
            print(message.type + ":" + message.content)

        print("-------------------------")
        print("Chatbot ")
        print("-------------------------")
        print(f"Bot: {response.content}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGood Bye!")
          