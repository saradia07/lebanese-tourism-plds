import pandas as pd
from pathlib import Path

df = pd.read_csv(
    "data/processed/comments_with_language.csv",
    keep_default_na=False
)

df["approved"] = ""

output = Path("data/processed/review_comments.xlsx")

if output.exists():
    raise SystemExit("Review file already exists.")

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

    df.to_excel(writer, index=False, sheet_name="Comments")

    sheet = writer.sheets["Comments"]
    sheet.set_column("A:A", 8)
    sheet.set_column("B:B", 80)
    sheet.set_column("C:D", 24)
    sheet.freeze_panes(1, 0)
    sheet.autofilter(0, 0, len(df), len(df.columns) - 1)

print("Review file created successfully!")