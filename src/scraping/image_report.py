
from pathlib import Path
from PIL import Image
import csv

PROJECT_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = PROJECT_DIR / "data" / "images" / "raw"
FILTERED_DIR = PROJECT_DIR / "data" / "images" / "filtered"
REPORT_DIR = PROJECT_DIR / "outputs"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

extensions = {".jpg", ".jpeg", ".png", ".webp"}

images = sorted([
    p for p in FILTERED_DIR.iterdir()
    if p.is_file() and p.suffix.lower() in extensions
])

rows = []

for path in images:
    with Image.open(path) as img:
        rows.append({
            "filename": path.name,
            "width": img.width,
            "height": img.height,
            "format": img.format,
            "status": "Technically valid"
        })

report_path = REPORT_DIR / "image_quality_report.csv"

with open(report_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["filename", "width", "height", "format", "status"]
    )
    writer.writeheader()
    writer.writerows(rows)

print("IMAGE COLLECTION REPORT")
print("Original images:", len(list(RAW_DIR.iterdir())))
print("Filtered images:", len(images))
print("Report created:", report_path)
