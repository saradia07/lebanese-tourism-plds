import json
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from pathlib import Path


class TranscriptVisualizer:
    """Visualize transcript sentiment and NER results."""

    def __init__(self):
        self.data = pd.read_csv(
            "outputs/transcript_analysis.csv"
        )

        self.folder = Path("outputs/figures")
        self.folder.mkdir(parents=True, exist_ok=True)

    def plot_sentiment(self) -> None:

        counts = self.data["sentiment"].value_counts()
        counts = counts.reindex(
            ["positive", "neutral", "negative"],
            fill_value=0
        )

        self.plot(
            ["Positive", "Neutral", "Negative"],
            counts.values,
            "Transcript Sentiment Distribution",
            "Number of Transcripts",
            "transcript_sentiment.png"
        )

    def plot_entities(self) -> None:

        counts = Counter()

        for row in self.data["entities"]:
            entities = json.loads(row)

            for entity in entities:
                counts[entity["type"]] += 1

        self.plot(
            ["Locations", "Organisations", "People"],
            [counts["LOC"], counts["ORG"], counts["PER"]],
            "Named Entity Distribution",
            "Number of Entity Entries",
            "transcript_ner.png"
        )

    def plot(self, labels, values, title: str,
             ylabel: str, filename: str) -> None:

        fig, ax = plt.subplots(figsize=(8, 5))

        bars = ax.bar(
            labels,
            values,
            color=["#AA88D2", "#C6AEE6", "#E4D7F5"],
            edgecolor="#8464AD",
            width=0.6
        )

        ax.bar_label(bars, padding=5)
        ax.set_title(title, fontsize=15, fontweight="bold")
        ax.set_ylabel(ylabel)

        ax.set_ylim(0, max(1, max(values)) * 1.2)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.2)

        fig.tight_layout()
        fig.savefig(self.folder / filename, dpi=300)

        plt.close(fig)

        print(f"Created: {filename}")


if __name__ == "__main__":
    visualizer = TranscriptVisualizer()
    visualizer.plot_sentiment()
    visualizer.plot_entities()