import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage


def main():
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model_name = os.getenv("GROQ_MODEL","openai/gpt-oss-20b").strip()

    if not api_key:
        sys.exit("Groq Api key is missing.")

    if not model_name:
        sys.exit("Groq model name is missing.")

    chat_history = [
        HumanMessage(
        content="I ordered a laptop yesterday. Can you help me track it?"
        ),

        AIMessage(
            content="You can track your laptop using the tracking link sent to your registered email."
        )
    ]        

    prompt_template = ChatPromptTemplate.from_messages([

        ("system", "You are a helpful customer support assistant. Provide answer in 150 words only"),

        MessagesPlaceholder(variable_name="chat_history"),

        ("human", "{question}"),
    ])

    question = "I have not received the tracking link. Can you help me with that?"    

    prompt = prompt_template.format_messages(
        chat_history=chat_history,
        question=question
    )

    llm = ChatGroq(model=model_name, api_key=api_key)

    response = llm.invoke(prompt)

    print(response.type + " : " + response.content)

    chat_history.append(HumanMessage(content=question))
    chat_history.append(AIMessage(content=response.content))

    for message in chat_history:
        print(message.type + " : " + message.content)

if __name__ == "__main__":
    main()