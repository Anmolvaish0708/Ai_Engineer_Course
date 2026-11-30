import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import FewShotChatMessagePromptTemplate, ChatPromptTemplate

def main():
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY","").strip()
    model_name = os.getenv("GROQ_MODEL","openai/gpt-oss-20b").strip()

    if not api_key:
        sys.exit("Api key is missing.")

    if not model_name:
        sys.exit("Model name is missing.")    

    examples = [
            {"word": "happy", "description": "a smiling face"},
            {"word": "sad", "description": "a frowning face"},
            {"word": "tired", "description": "a yawing face"},
        ]

    example_prompt = ChatPromptTemplate.from_messages([
        ("human","{word}"),
        ("ai","{description}")
    ])    

    few_shot_prompt = FewShotChatMessagePromptTemplate(
        examples=examples,
        example_prompt=example_prompt
    )

    prompt = ChatPromptTemplate([
        ("system","Describe one feeling as a face. Follow the examples: "),
        few_shot_prompt,
        ("human","{word}")
    ])

    word = "surprised"
    messages = prompt.format_messages(word=word)

    print(f"messages: {messages}")

    llm = ChatGroq(model=model_name, api_key=api_key)
            
    response = llm.invoke(messages)
    
           
    print(f"answer: {response.content}")

if __name__ == "__main__":
    main()