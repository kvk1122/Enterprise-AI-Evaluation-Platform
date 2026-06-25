from app.services.openai_service import openai_response
from app.services.anthropic_service import anthropic_response
from app.services.gemini_service import gemini_response

def generate_response(
    model_name: str,
    question: str
):

    print("=" * 50)
    print("DISPATCHER")
    print("Model:", model_name)
    print("Question:", question)
    print("=" * 50)

    if model_name.startswith("gpt"):
        return openai_response(
            question=question,
            model=model_name
        )

    elif model_name.startswith("claude"):
        return anthropic_response(question)

    elif model_name.startswith("gemini"):
        return gemini_response(
            question=question,
            model=model_name
        )

    else:
        raise ValueError(
            f"Unknown model: {model_name}"
        )