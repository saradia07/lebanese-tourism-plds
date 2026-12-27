
from pathlib import Path
from PIL import Image
import matplotlib.pyplot as plt
import math

PROJECT_DIR = Path(__file__).resolve().parents[2]
IMAGE_DIR = PROJECT_DIR / "data" / "images" / "filtered"

extensions = {".jpg", ".jpeg", ".png", ".webp"}

files = sorted([
    p for p in IMAGE_DIR.iterdir()
    if p.suffix.lower() in extensions
])

if not files:
    print("No images found!")
    raise SystemExit

columns = 3
rows = math.ceil(len(files) / columns)

fig, axes = plt.subplots(rows, columns, figsize=(12, rows * 4))
axes = axes.flatten()

for ax, path in zip(axes, files):
    with Image.open(path) as img:
        ax.imshow(img.convert("RGB"))
    ax.set_title(path.name, fontsize=8)
    ax.axis("off")

for ax in axes[len(files):]:
    ax.axis("off")

plt.tight_layout()

output = PROJECT_DIR / "data" / "images" / "contact_sheet.jpg"
plt.savefig(output, dpi=150, bbox_inches="tight")
plt.close()

print(f"Contact sheet saved: {output}")
print(f"Images previewed: {len(files)}")
