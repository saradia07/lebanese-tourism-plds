import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load reviewed labels
human = pd.read_excel(
    "data/processed/evaluation_sample.xlsx"
)

# Load Gemini predictions
gemini = pd.read_csv(
    "data/processed/comments_with_sentiment.csv"
)

# Match comments using their IDs
df = human.merge(
    gemini[["id", "sentiment"]],
    on="id",
    how="left",
    validate="one_to_one"
)

df["human_sentiment"] = (
    df["human_sentiment"].fillna("")
    .str.strip().str.title()
)

labels = ["Positive", "Neutral", "Negative"]

if (
    len(df) != 60
    or not df["human_sentiment"].isin(labels).all()
    or not df["sentiment"].isin(labels).all()
):
    raise ValueError("Check missing or invalid labels.")

# Calculate accuracy
accuracy = (
    df["human_sentiment"] == df["sentiment"]
).mean()

print(f"Accuracy: {accuracy:.2%}")

# Confusion matrix
cm = pd.crosstab(
    df["human_sentiment"],
    df["sentiment"]
).reindex(
    index=labels,
    columns=labels,
    fill_value=0
)

print("\nConfusion Matrix:")
print(cm)

# Calculate evaluation metrics
results = []

for label in labels:

    tp = cm.loc[label, label]

    precision = tp / max(cm[label].sum(), 1)
    recall = tp / max(cm.loc[label].sum(), 1)

    f1 = (
        2 * precision * recall / (precision + recall)
        if precision + recall > 0 else 0
    )

    results.append({
        "Sentiment": label,
        "Precision": precision,
        "Recall": recall,
        "F1-score": f1
    })

metrics = pd.DataFrame(results)

print("\nEvaluation Metrics:")
print(metrics.round(3))

print("\nMacro F1-score:")
print(round(metrics["F1-score"].mean(), 3))

# Save results
output = Path("outputs/text")
output.mkdir(parents=True, exist_ok=True)

metrics.to_csv(
    output / "evaluation_metrics.csv",
    index=False
)

cm.to_csv(output / "confusion_matrix.csv")

# Plot confusion matrix
plt.figure(figsize=(7, 6))
plt.imshow(cm, cmap="Blues")
plt.colorbar()

plt.xticks(range(3), labels)
plt.yticks(range(3), labels)

for i in range(3):
    for j in range(3):
        plt.text(j, i, cm.iloc[i, j],
                 ha="center", va="center")

plt.xlabel("Gemini Prediction")
plt.ylabel("Reviewed Label")
plt.title("Sentiment Analysis - Confusion Matrix")

plt.tight_layout()
plt.savefig(output / "confusion_matrix.png", dpi=300)
plt.close()

print("\nEvaluation completed successfully!")