import pandas as pd
from pathlib import Path

df = pd.read_csv(
    "data/processed/comments_with_sentiment.csv"
)

# Select 20 comments from each predicted category
samples = []

for sentiment in ["Positive", "Neutral", "Negative"]:

    sample = df[df["sentiment"] == sentiment].sample(
        n=20,
        random_state=42
    )

    samples.append(sample)

# Combine and shuffle the 60 comments
evaluation = pd.concat(samples)

evaluation = evaluation.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# Hide Gemini predictions
evaluation = evaluation[["id", "text"]].copy()

evaluation["human_sentiment"] = ""

# Save evaluation file
output = Path("data/processed/evaluation_sample.xlsx")

if output.exists():
    raise SystemExit("Evaluation file already exists.")

with pd.ExcelWriter(
    output,
    engine="xlsxwriter",
    engine_kwargs={
        "options": {
            "strings_to_formulas": False,
            "strings_to_urls": False
        }
    }
) as writer:

    evaluation.to_excel(
        writer,
        index=False,
        sheet_name="Evaluation"
    )

    sheet = writer.sheets["Evaluation"]

    sheet.set_column("A:A", 10)
    sheet.set_column("B:B", 85)
    sheet.set_column("C:C", 25)
    sheet.freeze_panes(1, 0)

print("Evaluation file created successfully!")
print("Total evaluation comments:", len(evaluation))