import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

# Shared model
MODEL_NAME = "gemini-3.5-flash-lite"


# Initialize Gemini client
def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    return genai.Client(api_key=api_key)


# Send a request to Gemini
def generate_response(contents, config=None):
    client = get_client()

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=contents,
        config=config
    )

    return response.text