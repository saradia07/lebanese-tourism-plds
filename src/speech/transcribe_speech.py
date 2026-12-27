import csv
import time
import wave
from pathlib import Path
from pydantic import BaseModel, Field
from src.llm.gemini_client import LLMClient


class SpeechResult(BaseModel):
    detected_language: str
    transcript: str = Field(min_length=1)


class SpeechAnalyzer:
    """Transcribe speech using the shared LLMClient."""

    def __init__(self):
        self.client = LLMClient()

        self.prompt = Path(
            "prompts/speech_prompt.txt"
        ).read_text(encoding="utf-8")

    def transcribe(self, audio_path: str) -> dict:
        """Transcribe an audio file."""

        return self.client.transcribe_audio(
            audio_path,
            self.prompt,
            SpeechResult
        )


if __name__ == "__main__":
    analyzer = SpeechAnalyzer()

    audio_folder = Path("data/audio")
    output_folder = Path("outputs/transcripts")

    output_folder.mkdir(parents=True, exist_ok=True)

    records = []

    for audio in sorted(audio_folder.glob("*.wav")):

        try:
            with wave.open(str(audio), "rb") as file:
                duration = (
                    file.getnframes() / file.getframerate()
                )

            start = time.perf_counter()

            result = analyzer.transcribe(str(audio))

            processing_time = time.perf_counter() - start

            transcript_file = output_folder / f"{audio.stem}.txt"

            transcript_file.write_text(
                result["transcript"],
                encoding="utf-8"
            )

            records.append({
                "track_id": audio.stem,
                "duration_s": round(duration, 2),
                "detected_language": result["detected_language"],
                "model_size": analyzer.client.model,
                "processing_time_s": round(processing_time, 2)
            })

            print(f"{audio.stem}: Completed!")

        except Exception as error:
            print(f"{audio.stem}: Failed - {error}")

    with open(
        "outputs/transcripts.csv",
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(file, fieldnames=[
            "track_id",
            "duration_s",
            "detected_language",
            "model_size",
            "processing_time_s"
        ])

        writer.writeheader()
        writer.writerows(records)

    print(f"Successfully transcribed: {len(records)}")