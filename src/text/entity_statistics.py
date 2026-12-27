import json
import pandas as pd
from pathlib import Path
from collections import Counter

df = pd.read_csv("outputs/text_results.csv")

counts = {
    "PER": Counter(),
    "LOC": Counter(),
    "ORG": Counter()
}

for value in df["entities"]:
    entities = json.loads(value)

    for entity in entities:
        category = entity["type"]
        name = entity["text"].strip().casefold()

        if category in counts:
            counts[category][name] += 1

rows = []

for category, counter in counts.items():

    print(f"\n{category}: {sum(counter.values())} mentions")

    for rank, (name, frequency) in enumerate(
        counter.most_common(10), start=1
    ):
        rows.append({
            "type": category,
            "rank": rank,
            "entity": name,
            "frequency": frequency
        })

output = Path("outputs/text")
output.mkdir(parents=True, exist_ok=True)

pd.DataFrame(
    rows,
    columns=["type", "rank", "entity", "frequency"]
).to_csv(
    output / "top_entities.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nEntity statistics saved successfully!")