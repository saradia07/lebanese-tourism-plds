import os
import json
from pathlib import Path
from dotenv import load_dotenv
from apify_client import ApifyClient

load_dotenv()

client = ApifyClient(os.getenv("APIFY_TOKEN"))

urls = [
    "https://www.instagram.com/reel/DhQC_hsqMTf/",
    "https://www.instagram.com/reel/DhGJv8MoNzJ/",
    "https://www.instagram.com/reel/Dg-AqksIlob/",
    "https://www.instagram.com/reel/DgDQVW6qUPy/",
    "https://www.instagram.com/reel/Df9L47JKIHC/",
    "https://www.instagram.com/reel/Dfuipe7q6Wf/",
    "https://www.instagram.com/reel/DdrFZoYqT-r/",
    "https://www.instagram.com/reel/DdouaNtKl8_/",
    "https://www.instagram.com/reel/Dci6XOnK5se/"
]

run = client.actor("apify/instagram-reel-scraper").call(
    run_input={"username": urls}
)

dataset_id = (
    run.default_dataset_id
    if hasattr(run, "default_dataset_id")
    else run["defaultDatasetId"]
)

items = client.dataset(dataset_id).list_items().items

results = []

for item in items:
    results.append({
        "url": item.get("inputUrl"),
        "account": item.get("ownerUsername"),
        "duration": item.get("videoDuration"),
        "video_available": bool(item.get("videoUrl")),
        "error": item.get("error")
    })

folder = Path("data/raw/speech")
folder.mkdir(parents=True, exist_ok=True)

with open(folder / "reels_metadata.json", "w", encoding="utf-8") as file:
    json.dump(results, file, ensure_ascii=False, indent=4)

print("Records collected:", len(results))
print("Data saved successfully!")