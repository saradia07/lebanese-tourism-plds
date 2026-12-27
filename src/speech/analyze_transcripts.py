import csv
import json
from pathlib import Path
from typing import Literal
from pydantic import BaseModel, Field
from src.llm.gemini_client import LLMClient


class Entity(BaseModel):
    text: str = Field(min_length=1)
    type: Literal["PER", "LOC", "ORG"]


class TranscriptResult(BaseModel):
    sentiment: Literal["positive", "negative", "neutral"]
    sentiment_score: float = Field(ge=0, le=1)
    entities: list[Entity]


class TranscriptAnalyzer:
    """Perform sentiment analysis and NER on transcripts."""

    def __init__(self):
        self.client = LLMClient()

        self.prompt = Path(
            "prompts/transcript_analysis_prompt.txt"
        ).read_text(encoding="utf-8")

    def analyze(self, transcript: str) -> dict:

        full_prompt = self.prompt + "\n\nTranscript:\n" + transcript

        return self.client.analyze_text(
            full_prompt,
            TranscriptResult
        )


if __name__ == "__main__":
    analyzer = TranscriptAnalyzer()

    folder = Path("outputs/transcripts")
    records = []

    for file in sorted(folder.glob("*.txt")):

        try:
            transcript = file.read_text(encoding="utf-8")

            result = analyzer.analyze(transcript)

            records.append({
                "track_id": file.stem,
                "sentiment": result["sentiment"],
                "sentiment_score": result["sentiment_score"],
                "entities": json.dumps(
                    result["entities"],
                    ensure_ascii=False
                )
            })

            print(f"{file.stem}: Completed!")
            print("Sentiment:", result["sentiment"])
            print("Entities:", result["entities"])

        except Exception as error:
            print(f"{file.stem}: Failed - {error}")

    with open(
        "outputs/transcript_analysis.csv",
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(file, fieldnames=[
            "track_id",
            "sentiment",
            "sentiment_score",
            "entities"
        ])

        writer.writeheader()
        writer.writerows(records)

    print(f"Successfully analyzed: {len(records)}")
    print("Invalid responses:", analyzer.client.invalid_responses)