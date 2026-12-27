import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


class SpeechVisualizer:
    """Generate speech analysis charts."""

    def __init__(self):
        self.data = pd.read_csv("outputs/transcripts.csv")

        self.folder = Path("outputs/figures")
        self.folder.mkdir(parents=True, exist_ok=True)

    def plot(self, column: str, title: str,
             ylabel: str, filename: str) -> None:

        fig, ax = plt.subplots(figsize=(8, 5))

        bars = ax.bar(
            self.data["track_id"],
            self.data[column],
            color="#C4A7E7",
            edgecolor="#8464AD",
            width=0.6
        )

        ax.bar_label(bars, fmt="%.2f", padding=5)

        ax.set_title(title, fontsize=15, fontweight="bold")
        ax.set_xlabel("Audio Track")
        ax.set_ylabel(ylabel)

        ax.set_ylim(0, self.data[column].max() * 1.2)

        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        ax.set_axisbelow(True)
        ax.grid(axis="y", alpha=0.2)

        if column == "processing_time_s":
            fig.text(
                0.5, 0.02,
                "Reel 01 was retrieved from the local cache.",
                ha="center", fontsize=9, color="gray"
            )

        fig.tight_layout(rect=[0, 0.06, 1, 1])

        fig.savefig(self.folder / filename, dpi=300)

        plt.close(fig)

        print(f"Created: {filename}")


if __name__ == "__main__":
    visualizer = SpeechVisualizer()

    visualizer.plot(
        "duration_s",
        "Audio Duration per Reel",
        "Duration (seconds)",
        "audio_duration.png"
    )

    visualizer.plot(
        "processing_time_s",
        "Transcription Processing Time per Reel",
        "Processing Time (seconds)",
        "processing_time.png"
    )