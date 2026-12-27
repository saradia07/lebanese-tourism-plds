import os
import requests
import subprocess
import imageio_ffmpeg
from pathlib import Path
from dotenv import load_dotenv
from apify_client import ApifyClient

load_dotenv()

client = ApifyClient(os.getenv("APIFY_TOKEN"))

run = client.actor(
    "apify/instagram-reel-scraper"
).last_run(status="SUCCEEDED")

items = run.dataset().list_items().items

selected = {
    "DhQC_hsqMTf": "reel_01",
    "Dg-AqksIlob": "reel_03",
    "DgDQVW6qUPy": "reel_04",
    "Df9L47JKIHC": "reel_05",
    "DdouaNtKl8_": "reel_08"
}

folder = Path("data/raw/speech")
folder.mkdir(parents=True, exist_ok=True)

class AudioExtractor:

    def extract(self, url, name):
        video = folder / f"{name}.mp4"
        audio = folder / f"{name}.wav"

        response = requests.get(url, timeout=60)
        response.raise_for_status()
        video.write_bytes(response.content)

        subprocess.run([
            imageio_ffmpeg.get_ffmpeg_exe(),
            "-y", "-i", str(video),
            "-vn", "-ac", "1",
            "-ar", "16000",
            str(audio)
        ], check=True)

        print(f"{name}: Audio extracted successfully!")

extractor = AudioExtractor()

for item in items:
    code = item.get("shortCode")

    if code in selected and item.get("videoUrl"):
        name = selected[code]

        audio = folder / f"{name}.wav"

        if audio.exists() and audio.stat().st_size > 44:
            print(f"{name}: Already extracted")
            continue

        try:
            extractor.extract(item["videoUrl"], name)
        except Exception as error:
            print(f"{name}: Extraction failed - {error}")