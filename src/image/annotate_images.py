import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]

IMAGE_DIR = ROOT / "data" / "images" / "filtered"
OUTPUT_DIR = ROOT / "outputs" / "annotated"
JSON_FILE = ROOT / "outputs" / "image_objects.json"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def annotate_images():

    results = json.loads(
        JSON_FILE.read_text(encoding="utf-8")
    )

    for item in results:

        image_path = IMAGE_DIR / item["filename"]

        image = Image.open(image_path).convert("RGB")
        draw = ImageDraw.Draw(image)

        width, height = image.size

        for obj in item["objects"]["objects"]:

            box = obj["bounding_box"]

            x1 = int(box["x_min"] * width / 1000)
            y1 = int(box["y_min"] * height / 1000)
            x2 = int(box["x_max"] * width / 1000)
            y2 = int(box["y_max"] * height / 1000)

            draw.rectangle(
                [x1, y1, x2, y2],
                outline="red",
                width=4
            )

            label = (
                f"{obj['label']} "
                f"({obj['confidence']:.2f})"
            )

            draw.text(
                (x1, max(0, y1 - 20)),
                label,
                fill="red"
            )

        output_path = OUTPUT_DIR / item["filename"]
        image.save(output_path)

        print(f"Annotated: {item['filename']}")


if __name__ == "__main__":
    annotate_images()