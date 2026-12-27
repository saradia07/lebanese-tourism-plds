
from pathlib import Path
import csv

PROJECT_DIR = Path(__file__).resolve().parents[2]

IMAGE_DIR = PROJECT_DIR / "data" / "images" / "filtered"
CSV_FILE = PROJECT_DIR / "data" / "images" / "image_metadata.csv"

extensions = {".jpg", ".jpeg", ".png", ".webp"}

images = sorted([
    file for file in IMAGE_DIR.iterdir()
    if file.is_file() and file.suffix.lower() in extensions
])

with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)

    writer.writerow([
        "image_id",
        "filename",
        "source",
        "category",
        "location",
        "quality_status"
    ])

    for index, image in enumerate(images, start=1):
        writer.writerow([
            index,
            image.name,
            "Instagram",
            "Tourism",
            "Unknown",
            "Pending_visual_review"
        ])

print(f"Metadata created successfully!")
print(f"Total images recorded: {len(images)}")
print(f"Saved to: {CSV_FILE}")
