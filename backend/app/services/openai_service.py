import os

from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def openai_response(
    question: str,
    model: str = "gpt-4.1-mini"
):
    
    print("===== OPENAI SERVICE CALLED =====")
    print("Question:", question)
    print("Model:", model)

    try:

        response = client.responses.create(
            model=model,
            input=question
        )

        return response.output_text

    except Exception as e:

        return f"OpenAI Error: {str(e)}"