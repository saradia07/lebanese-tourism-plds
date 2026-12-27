import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv(
    "data/processed/comments_with_sentiment.csv"
)

counts = df["sentiment"].value_counts().reindex(
    ["Positive", "Neutral", "Negative"],
    fill_value=0
)

colors = ["#2ECC71", "#95A5A6", "#E74C3C"]

output = Path("outputs/text")
output.mkdir(parents=True, exist_ok=True)

# Pie chart
plt.figure(figsize=(8, 6))

plt.pie(
    counts,
    labels=counts.index,
    autopct="%1.1f%%",
    colors=colors,
    startangle=90
)

plt.title("Lebanese Tourism - Sentiment Distribution")
plt.tight_layout()
plt.savefig(output / "sentiment_pie.png", dpi=300)
plt.close()

# Bar chart
plt.figure(figsize=(8, 6))

bars = plt.bar(
    counts.index,
    counts.values,
    color=colors
)

plt.bar_label(bars, padding=3)
plt.title("Instagram Comments by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Comments")
plt.ylim(0, counts.max() * 1.15)
plt.tight_layout()
plt.savefig(output / "sentiment_bar.png", dpi=300)
plt.close()

print("Charts created successfully!")