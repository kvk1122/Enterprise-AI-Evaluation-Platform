import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

def gemini_response(
    question: str,
    model: str = "gemini-2.0-flash-lite"
):

    print("=" * 50)
    print("GEMINI SERVICE")
    print("Model:", model)
    print("Question:", question)
    print("=" * 50)

    response = client.models.generate_content(
        model=model,
        contents=question
    )

    print("Gemini Response:")
    print(response.text)

    return response.text