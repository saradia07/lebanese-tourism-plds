from pathlib import Path
from src.llm.gemini_client import get_client, generate_response

# Select one audio file
audio_folder = Path("data/raw/speech")
audio_files = sorted(audio_folder.glob("*.wav"))

if not audio_files:
    raise FileNotFoundError("No WAV files found.")

audio_path = audio_files[0]

print("Testing:", audio_path.name)

# Upload audio to Gemini
client = get_client()
audio = client.files.upload(file=audio_path)

# Test prompt
prompt = """
Listen to this audio and provide:
1. Spoken language
2. Transcription in the original language
3. Brief summary in English

Do not invent unclear speech.
"""

# Send audio and prompt to shared Gemini module
result = generate_response([audio, prompt])

print(result)
