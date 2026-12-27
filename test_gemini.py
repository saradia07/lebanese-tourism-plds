from src.llm.gemini_client import generate_response

result = generate_response(
    "Reply with: Gemini connection successful."
)

print(result)