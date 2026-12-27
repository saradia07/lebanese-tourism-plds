
from pathlib import Path
from PIL import Image, UnidentifiedImageError
import shutil
import hashlib

# 1. Define project folders
PROJECT_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = PROJECT_DIR / "data" / "images" / "raw"
FILTERED_DIR = PROJECT_DIR / "data" / "images" / "filtered"

# 2. Create filtered folder if it does not exist
FILTERED_DIR.mkdir(parents=True, exist_ok=True)

# 3. Supported image formats
SUPPORTED_FORMATS = {".jpg", ".jpeg", ".png", ".webp"}

# 4. Minimum image dimensions
MIN_WIDTH = 200
MIN_HEIGHT = 200

# 5. Track results
valid_count = 0
invalid_count = 0
duplicate_count = 0

seen_hashes = set()

print("Starting image filtering...")
print("-" * 40)

# 6. Read all files from raw folder
for image_path in RAW_DIR.iterdir():

    if not image_path.is_file():
        continue

    if image_path.suffix.lower() not in SUPPORTED_FORMATS:
        print(f"Skipped unsupported file: {image_path.name}")
        continue

    try:
        # 7. Check if image can be opened
        with Image.open(image_path) as img:
            img.verify()

        # 8. Read image dimensions
        with Image.open(image_path) as img:
            width, height = img.size

        if width < MIN_WIDTH or height < MIN_HEIGHT:
            print(f"Too small: {image_path.name}")
            invalid_count += 1
            continue

        # 9. Check for exact duplicate files
        file_hash = hashlib.sha256(image_path.read_bytes()).hexdigest()

        if file_hash in seen_hashes:
            print(f"Duplicate: {image_path.name}")
            duplicate_count += 1
            continue

        seen_hashes.add(file_hash)

        # 10. Copy accepted image to filtered folder
        shutil.copy2(
            image_path,
            FILTERED_DIR / image_path.name
        )

        valid_count += 1
        print(f"Accepted: {image_path.name} ({width}x{height})")

    except (UnidentifiedImageError, OSError, ValueError):
        print(f"Invalid image: {image_path.name}")
        invalid_count += 1

# 11. Print final report
print("-" * 40)
print("IMAGE FILTERING REPORT")
print(f"Accepted images: {valid_count}")
print(f"Invalid or too-small images: {invalid_count}")
print(f"Exact duplicates: {duplicate_count}")
print(f"Total files processed: {valid_count + invalid_count + duplicate_count}")
print("Filtering completed!")
