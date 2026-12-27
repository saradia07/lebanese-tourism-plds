import json
import csv
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]

JSON_FILE = ROOT / "outputs" / "image_objects.json"
TABLES_DIR = ROOT / "outputs" / "tables"

TABLES_DIR.mkdir(parents=True, exist_ok=True)


def create_statistics():

    results = json.loads(
        JSON_FILE.read_text(encoding="utf-8")
    )

    object_rows = []
    image_rows = []
    label_counter = Counter()

    for item in results:

        filename = item["filename"]
        objects = item["objects"]["objects"]

        confidences = []

        for obj in objects:

            label_counter[obj["label"]] += 1
            confidences.append(obj["confidence"])

            object_rows.append({
                "filename": filename,
                "label": obj["label"],
                "confidence": obj["confidence"],
                "color": obj["color"],
                "size": obj["size"],
                "position": obj["position"],
                "bounding_box": json.dumps(
                    obj["bounding_box"]
                )
            })

        image_rows.append({
            "filename": filename,
            "object_count": len(objects),
            "attribute_count": len(objects) * 3,
            "average_confidence": round(
                sum(confidences) / len(confidences), 3
            ) if confidences else 0
        })

    # Export object details
    with open(
        TABLES_DIR / "image_objects.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=object_rows[0].keys()
        )

        writer.writeheader()
        writer.writerows(object_rows)

    # Export image statistics
    with open(
        TABLES_DIR / "image_statistics.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=image_rows[0].keys()
        )

        writer.writeheader()
        writer.writerows(image_rows)

    # Export object frequency
    with open(
        TABLES_DIR / "object_frequency.csv",
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.writer(file)
        writer.writerow(["object_label", "frequency"])

        for label, count in label_counter.most_common():
            writer.writerow([label, count])

    print("\nIMAGE STATISTICS COMPLETED")
    print(f"Images: {len(image_rows)}")
    print(f"Objects: {len(object_rows)}")
    print(f"Attributes: {len(object_rows) * 3}")
    print(f"Unique object labels: {len(label_counter)}")
    print(f"Files saved in: {TABLES_DIR}")


if __name__ == "__main__":
    create_statistics()