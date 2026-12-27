import pandas as pd
import re
from pathlib import Path

df = pd.read_csv(
    "data/raw/instagram_comments_complete.csv",
    dtype=str,
    keep_default_na=False
)

print("Original comments:", len(df))

# Remove duplicate comments using their IDs
duplicates = (
    df["comment_id"].ne("") &
    df["comment_id"].duplicated()
)

df = df.loc[~duplicates].copy()

print("After removing duplicates:", len(df))

# Remove empty comments
df = df[df["text"].str.strip().ne("")].copy()

# Clean text and mask personal information
def clean_text(text):
    text = re.sub(r"https?://\S+|www\.\S+", "[URL]", text)
    text = re.sub(r"[\w.+-]+@[\w.-]+\.\w+", "[EMAIL]", text)
    text = re.sub(r"@[\w.]+", "[USER]", text)
    text = re.sub(r"(?<!\w)\+?\d(?:[\s().-]*\d){6,14}(?!\w)", "[PHONE]", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

df["text"] = df["text"].apply(clean_text)

# Remove identifying metadata
df = df[["text"]].copy()
df.reset_index(drop=True, inplace=True)
df.insert(0, "id", range(1, len(df) + 1))

# Save the processed dataset
Path("data/processed").mkdir(parents=True, exist_ok=True)

df.to_csv(
    "data/processed/cleaned_comments.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Cleaned comments:", len(df))
print("Cleaned CSV saved successfully!")