import json
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from collections import Counter

df = pd.read_csv("outputs/text_results.csv")

output = Path("outputs/text")
output.mkdir(parents=True, exist_ok=True)

counts = df["sentiment"].value_counts().reindex(
    ["Positive", "Neutral", "Negative"],
    fill_value=0
)

colors = ["#2ECC71", "#3498DB", "#E74C3C"]

# Final sentiment pie chart
plt.figure(figsize=(7, 7))

plt.pie(
    counts.values,
    labels=counts.index,
    autopct="%1.1f%%",
    colors=colors,
    startangle=90
)

plt.title(f"Text Sentiment Distribution (n={len(df)})")
plt.tight_layout()
plt.savefig(output / "final_sentiment_pie.png", dpi=300)
plt.close()

# Final sentiment bar chart
plt.figure(figsize=(8, 6))

bars = plt.bar(
    counts.index,
    counts.values,
    color=colors
)

plt.bar_label(bars, padding=3)
plt.title(f"Sentiment Analysis (n={len(df)})")
plt.ylabel("Number of Comments")
plt.ylim(0, counts.max() * 1.15)
plt.tight_layout()
plt.savefig(output / "final_sentiment_bar.png", dpi=300)
plt.close()

# Named entity distribution
entity_counts = Counter()

for value in df["entities"]:
    for entity in json.loads(value):
        entity_counts[entity["type"]] += 1

categories = ["PER", "LOC", "ORG"]
values = [entity_counts[c] for c in categories]

plt.figure(figsize=(8, 6))

bars = plt.bar(
    ["Person", "Location", "Organization"],
    values,
    color=["#9B59B6", "#3498DB", "#F39C12"]
)

plt.bar_label(bars, padding=3)
plt.title("Named Entity Distribution")
plt.ylabel("Number of Entity Mentions")
plt.ylim(0, max(max(values), 1) * 1.2)
plt.tight_layout()
plt.savefig(output / "entity_distribution.png", dpi=300)
plt.close()

print("Final charts created successfully!")