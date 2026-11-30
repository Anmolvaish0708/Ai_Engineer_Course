import os
import sys
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate

def main():
    load_dotenv()
    
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    model_name = os.getenv("GROQ_MODEL","openai/gpt-oss-20b").strip()
            
    if not api_key:
        sys.exit("Groq Api key is missing.")
            
    if not model_name:
        sys.exit("Groq model name is missing.") 

    examples = [
        {
            "message": "I want my money back",
            "category": "refund"
        },
        {
            "message": "I want to cancel my subscription",
            "category": "cancellation"
        },
        {
            "message": "I want to change my password",
            "category": "account"
        },
        {
            "message": "The product I received is defective",
            "category": "product"
        }
    ]    

    example_prompt = PromptTemplate.from_template(
        "Message: {message}\nCategory: {category}"
    )

    few_shot_prompt = FewShotPromptTemplate(
        examples=examples,
        example_prompt=example_prompt,
        prefix="""
        You are a customer support agent.
        Classify the customer message into one of the following categories: refund, cancellation, account, product.

        Here are some examples:
        """,
        suffix="""
        message: {input}
        category:
        """ ,
        input_variables = ["input"]
    )

    prompt = few_shot_prompt.format(input="I have not recieved my product.")

    # print(f"formatted prompt: {prompt}")

    llm = ChatGroq(model=model_name, api_key=api_key)
        
    response = llm.invoke(prompt)

       
    print(f"{response.content}")

if __name__ == "__main__":
    main()