import pandas as pd
import re

df = pd.read_csv(
    "data/processed/cleaned_comments.csv",
    keep_default_na=False
)

# Initial language screening
def detect_language(text):
    text = re.sub(r"\[(URL|USER|EMAIL|PHONE)\]", "", text)

    arabic = re.search(r"[\u0621-\u064A]", text)
    latin = re.search(r"[a-zA-Z]", text)

    if arabic and latin:
        return "Mixed"

    if arabic:
        return "Arabic"

    if latin:
        if re.search(r"[2356789]", text):
            return "Possible Arabizi"
        return "Latin - needs review"

    return "Other"

df["language_hint"] = df["text"].apply(detect_language)

df.to_csv(
    "data/processed/comments_with_language.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Language distribution:")
print(df["language_hint"].value_counts())

print("Total comments:", len(df))
print("CSV saved successfully!")