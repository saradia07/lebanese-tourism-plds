import json
import time
import re
import argparse
import pandas as pd
from pathlib import Path
from src.llm.gemini_client import generate_response

SOURCE = Path("data/processed/comments_with_sentiment.csv")
CHECKPOINT = Path("data/processed/ner_checkpoint.csv")
PROMPT = Path("prompts/text_ner.txt")
OUTPUT = Path("outputs/text_results.csv")

BATCH_SIZE = 20


class TextAnalyzer:
    """Extract entities and estimate sentiment confidence."""

    def analyze(self, comments: list) -> list:
        prompt = PROMPT.read_text(encoding="utf-8")

        response = generate_response(
            contents=prompt + "\n" + json.dumps(
                comments, ensure_ascii=False
            ),
            config={
                "temperature": 0,
                "response_mime_type": "application/json"
            }
        )

        results = json.loads(response)

        expected = {
            int(c["id"]): c["text"]
            for c in comments
        }

        if not isinstance(results, list):
            raise ValueError("Expected a JSON list")

        if (
            len(results) != len(comments)
            or {r["id"] for r in results} != set(expected)
        ):
            raise ValueError("Incorrect comment IDs")

        for result in results:
            score = result["sentiment_score"]

            if (
                isinstance(score, bool)
                or not isinstance(score, (int, float))
                or not 0 <= score <= 1
            ):
                raise ValueError("Invalid confidence score")

            if not isinstance(result["entities"], list):
                raise ValueError("Invalid entities list")

            for entity in result["entities"]:
                if entity["type"] not in {"PER", "LOC", "ORG"}:
                    raise ValueError("Invalid entity type")

                name = entity["text"].strip()

                if (
                    not name
                    or name.casefold() not in
                    expected[result["id"]].casefold()
                    or name.upper() in {"[USER]", "[URL]"}
                ):
                    raise ValueError(f"Invalid entity text: ID {result['id']}, entity {name!r}")

        return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args()

    df = pd.read_csv(SOURCE, keep_default_na=False)

    # Exclude emoji-only and placeholder-only comments.
    def contains_text(text):
        text = re.sub(
            r"\[(USER|URL|NAME|PHONE|EMAIL)\]",
            "",
            str(text),
            flags=re.IGNORECASE
        )
        return any(c.isalnum() for c in text)

    df = df[df["text"].apply(contains_text)].copy()

    if CHECKPOINT.exists():
        saved = pd.read_csv(
            CHECKPOINT, keep_default_na=False
        )
    else:
        saved = pd.DataFrame(
            columns=["id", "sentiment_score", "entities"]
        )

    pending = df[~df["id"].isin(saved["id"])]

    if args.limit is not None:
        pending = pending.head(args.limit)

    analyzer = TextAnalyzer()

    print("Eligible comments:", len(df))
    print("Previously completed:", len(saved))

    for start in range(0, len(pending), BATCH_SIZE):

        batch = pending.iloc[start:start + BATCH_SIZE]

        comments = batch[
            ["id", "text", "sentiment"]
        ].to_dict("records")

        try:
            results = analyzer.analyze(comments)

            for result in results:
                result["entities"] = json.dumps(
                    result["entities"],
                    ensure_ascii=False
                )

            saved = pd.concat(
                [saved, pd.DataFrame(results)],
                ignore_index=True
            )

            saved.to_csv(
                CHECKPOINT,
                index=False,
                encoding="utf-8-sig"
            )

            print(f"Completed: {len(saved)}/{len(df)}")

            if start + BATCH_SIZE < len(pending):
                time.sleep(20)

        except Exception as e:
            print("Stopped:", e)
            print("Previously completed results are saved.")
            return

    if set(df["id"]) == set(saved["id"]):

        final = df.merge(
            saved, on="id", validate="one_to_one"
        )

        final = final.rename(
            columns={"id": "comment_id"}
        )

        final = final[
            [
                "comment_id",
                "text",
                "sentiment",
                "sentiment_score",
                "entities"
            ]
        ]

        OUTPUT.parent.mkdir(parents=True, exist_ok=True)

        final.to_csv(
            OUTPUT,
            index=False,
            encoding="utf-8-sig"
        )

        print("Text analysis completed successfully!")

    else:
        print("Partial results saved successfully!")


if __name__ == "__main__":
    main()