import json
import logging
from pathlib import Path

from src.llm.gemini_client import LLMClient
from .detected_object import (
    ImageAnalysisResult,
    create_object_instance
)


ROOT = Path(__file__).resolve().parents[2]

IMAGE_DIR = ROOT / "data" / "images" / "filtered"
OUTPUT_DIR = ROOT / "outputs"

PROMPT_FILE = ROOT / "prompts" / "image_analysis_prompt.txt"


class ImageAnalyzer:

    def __init__(self):
        self.llm = LLMClient()
        self.logger = logging.getLogger(__name__)

        self.prompt = PROMPT_FILE.read_text(
            encoding="utf-8"
        )

    def analyze_one(self, image_path):

    result = self.llm.analyze_image(
        path=str(image_path),
        prompt=self.prompt,
        schema=ImageAnalysisResult
    )

    objects = [
        create_object_instance(item)
        for item in result["objects"]
    ]

    return {
        "objects": [
            obj.to_dict()
            for obj in objects
        ]
    }

    def analyze_all(self):

        OUTPUT_DIR.mkdir(exist_ok=True)

        results = []

        image_files = sorted(
            p for p in IMAGE_DIR.iterdir()
            if p.suffix.lower() in {
                ".jpg", ".jpeg", ".png", ".webp"
            }
        )

        print(f"Found {len(image_files)} images.")

        for index, image_path in enumerate(image_files, 1):

            print(
                f"Analyzing image {index}/{len(image_files)}: "
                f"{image_path.name}"
            )

            try:
                result = self.analyze_one(image_path)

                results.append({
                    "filename": image_path.name,
                    "objects": result
                })

                print("Successfully analyzed.")

            except Exception as error:
                self.logger.exception(
                    "Failed to analyze %s",
                    image_path.name
                )

                print(f"Error: {error}")

        output_file = OUTPUT_DIR / "image_objects.json"

        output_file.write_text(
            json.dumps(
                results,
                ensure_ascii=False,
                indent=4
            ),
            encoding="utf-8"
        )

        total_objects = sum(
            len(item["objects"]["objects"])
            for item in results
        )

        print("\nIMAGE ANALYSIS REPORT")
        print(f"Images analyzed: {len(results)}")
        print(f"Objects detected: {total_objects}")
        print(f"Attributes: {total_objects * 3}")
        print(f"Failed images: {len(image_files) - len(results)}")
        print(f"Results saved to: {output_file}")

        return results


if __name__ == "__main__":
    analyzer = ImageAnalyzer()

    image_path = IMAGE_DIR / "WhatsApp Image 2026-12-27 at 1.20.35 AM.jpeg"

    result = analyzer.analyze_one(image_path)

    output_file = OUTPUT_DIR / "image_objects.json"
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file.write_text(
        json.dumps(
            [{
                "filename": image_path.name,
                "objects": result
            }],
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    print(f"Results saved to: {output_file}")