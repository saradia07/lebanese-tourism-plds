import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs"


def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_text():
    comments = read_csv(ROOT / "data/comments.csv")
    results = read_csv(OUTPUT / "text_results.csv")

    comment_ids = {row["comment_id"] for row in comments}
    result_ids = {row["comment_id"] for row in results}

    require(
        len(comments) == len(comment_ids) == 337,
        "Unexpected comment count or duplicate comment IDs."
    )

    require(
        len(results) == len(result_ids) == 337,
        "Unexpected text result count or duplicate IDs."
    )

    require(
        comment_ids == result_ids,
        "Comment and result IDs do not match."
    )

    for row in results:
        require(
            row["sentiment"].lower() in
            {"positive", "negative", "neutral"},
            "Invalid text sentiment."
        )

        require(
            0 <= float(row["sentiment_score"]) <= 1,
            "Invalid text sentiment score."
        )

        require(
            isinstance(json.loads(row["entities"]), list),
            "Invalid text entities."
        )

    print("[PASS] Text analysis: 337 comments")

    return {
        "member": "Hala Serhan",
        "comments": len(comments),
        "results": len(results),
        "status": "Passed"
    }


def verify_images():
    image_folder = ROOT / "data/images/filtered"

    images = [
        path for path in image_folder.iterdir()
        if path.is_file() and path.suffix.lower()
        in {".jpg", ".jpeg", ".png", ".webp"}
    ]

    results = json.loads(
        (OUTPUT / "image_objects.json").read_text(
            encoding="utf-8"
        )
    )

    require(
        len(images) == len(results) == 18,
        "Image count does not match result count."
    )

    require(
        {path.name for path in images}
        == {row["filename"] for row in results},
        "Image filenames do not match results."
    )

    total_objects = sum(
        len(row["objects"]["objects"])
        for row in results
    )

    print("[PASS] Image analysis: 18 images")

    return {
        "member": "Celine Kalot",
        "images": len(images),
        "objects_detected": total_objects,
        "status": "Passed"
    }


def verify_speech():
    results = read_csv(OUTPUT / "transcripts.csv")

    transcripts = list(
        (OUTPUT / "transcripts").glob("*.txt")
    )

    expected_ids = {
        "reel_01", "reel_03", "reel_04",
        "reel_05", "reel_08"
    }

    require(
        len(results) == len(transcripts) == 5,
        "Unexpected transcription count."
    )

    require(
        {row["track_id"] for row in results}
        == {path.stem for path in transcripts}
        == expected_ids,
        "Transcript IDs do not match."
    )

    for path in transcripts:
        require(
            bool(path.read_text(encoding="utf-8").strip()),
            f"Empty transcript: {path.name}"
        )

    total_duration = sum(
        float(row["duration_s"]) for row in results
    )

    audio_files = list(
        (ROOT / "data/audio").glob("*.wav")
    )

    if audio_files:
        require(
            {path.stem for path in audio_files} == expected_ids,
            "Local audio IDs do not match transcripts."
        )

        print("[PASS] Local audio files verified")
    else:
        print("[INFO] Audio files not available locally")

    print("[PASS] Speech analysis: 5 transcripts")

    return {
        "member": "Sara Dia",
        "transcripts": len(transcripts),
        "total_duration_s": round(total_duration, 2),
        "local_audio_files": len(audio_files),
        "status": "Passed"
    }


def verify_bonus():
    results = read_csv(
        OUTPUT / "transcript_analysis.csv"
    )

    speech = read_csv(OUTPUT / "transcripts.csv")

    require(
        len(results) == 5,
        "Unexpected bonus analysis count."
    )

    require(
        {row["track_id"] for row in results}
        == {row["track_id"] for row in speech},
        "Bonus analysis IDs do not match transcripts."
    )

    for row in results:
        require(
            row["sentiment"].lower() in
            {"positive", "negative", "neutral"},
            "Invalid transcript sentiment."
        )

        require(
            0 <= float(row["sentiment_score"]) <= 1,
            "Invalid transcript sentiment score."
        )

        require(
            isinstance(json.loads(row["entities"]), list),
            "Invalid transcript entities."
        )

    print("[PASS] Bonus analysis: 5 transcripts")

    return {
        "member": "Sara Dia",
        "analyzed_transcripts": len(results),
        "status": "Passed"
    }


def smoke_test():
    from src.text.ner_analysis import TextAnalyzer
    from src.image.image_analyzer import ImageAnalyzer
    from src.speech.transcribe_speech import SpeechAnalyzer

    print("\nLIVE COMPONENT TESTS")

    results = read_csv(OUTPUT / "text_results.csv")

    sample = next(
        row for row in results
        if any(char.isalnum() for char in row["text"])
    )

    audio = ROOT / "data/audio/reel_01.wav"

    require(
        audio.is_file(),
        "Audio required for live speech testing."
    )

    image = next(
        path for path in
        sorted((ROOT / "data/images/filtered").iterdir())
        if path.is_file() and path.suffix.lower()
        in {".jpg", ".jpeg", ".png", ".webp"}
    )

    with tempfile.TemporaryDirectory() as folder:
        temporary = Path(folder)

        processed = temporary / "data/processed"
        processed.mkdir(parents=True)

        with open(
            processed / "approved_comments.csv",
            "w",
            encoding="utf-8-sig",
            newline=""
        ) as file:
            writer = csv.DictWriter(
                file, fieldnames=["id", "text"]
            )

            writer.writeheader()

            writer.writerow({
                "id": 1,
                "text": sample["text"]
            })

        environment = os.environ.copy()

        environment["PYTHONPATH"] = (
            str(ROOT) + os.pathsep
            + environment.get("PYTHONPATH", "")
        )

        subprocess.run(
            [
                sys.executable,
                "-m",
                "src.text.sentiment_analysis"
            ],
            cwd=temporary,
            env=environment,
            check=True
        )

        sentiment_results = read_csv(
            processed / "comments_with_sentiment.csv"
        )

        sentiment = sentiment_results[0]["sentiment"]

        require(
            sentiment.lower() in
            {"positive", "negative", "neutral"},
            "Live sentiment test failed."
        )

        print("[PASS] Live text sentiment test")

        text_analyzer = TextAnalyzer()

        text_result = text_analyzer.analyze([{
            "id": 1,
            "text": sample["text"],
            "sentiment": sentiment
        }])

        require(
            len(text_result) == 1,
            "Live text NER test failed."
        )

        print("[PASS] Live text NER test")

        image_analyzer = ImageAnalyzer()

        image_analyzer.llm.cache = temporary / "image_cache"
        image_analyzer.llm.cache.mkdir()

        image_result = image_analyzer.analyze_one(image)

        require(
            isinstance(image_result["objects"], list),
            "Live image test failed."
        )

        print("[PASS] Live image analysis test")

        speech_analyzer = SpeechAnalyzer()

        speech_analyzer.client.cache = temporary / "speech_cache"
        speech_analyzer.client.cache.mkdir()

        speech_result = speech_analyzer.transcribe(str(audio))

        require(
            bool(speech_result["transcript"].strip()),
            "Live speech test failed."
        )

        print("[PASS] Live speech analysis test")

    return {
        "text_sentiment": "Passed",
        "text_ner": "Passed",
        "image_analysis": "Passed",
        "speech_analysis": "Passed"
    }


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--smoke-test",
        action="store_true"
    )

    args = parser.parse_args()

    print("=" * 50)
    print("LEBANESE TOURISM - MULTIMODAL AI PROJECT")
    print("INTEGRATION AND VALIDATION")
    print("=" * 50)

    report = {
        "text_analysis": verify_text(),
        "image_analysis": verify_images(),
        "speech_analysis": verify_speech(),
        "bonus_analysis": verify_bonus()
    }

    report["saved_results_validation"] = "Passed"

    if args.smoke_test:
        report["live_component_tests"] = smoke_test()
    else:
        report["live_component_tests"] = "Not performed"

    report_file = OUTPUT / "integration_report.json"

    report_file.write_text(
        json.dumps(
            report,
            ensure_ascii=False,
            indent=4
        ),
        encoding="utf-8"
    )

    print("\nINTEGRATION CHECKS COMPLETED")
    print(f"Report saved to: {report_file}")


if __name__ == "__main__":
    os.chdir(ROOT)
    main()