import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
from apify_client import ApifyClient

load_dotenv()

token = os.getenv("APIFY_TOKEN")

if not token:
    raise ValueError("Apify API token is missing")

client = ApifyClient(token)

actor = client.actor("icoe-man/instagram-comments-scraper")

runs = actor.runs().list(
    limit=10,
    desc=True,
    status="SUCCEEDED"
).items

all_comments = []

for i, run in enumerate(runs, start=1):
    dataset_id = run.default_dataset_id

    comments = list(
        client.dataset(dataset_id).iterate_items()
    )

    for comment in comments:
        all_comments.append({
            "comment_id": comment.get("id"),
            "source_run": run.id,
            "text": comment.get("text"),
            "created_at": comment.get("createdAt")
        })

    print(f"Run {i}: {len(comments)} comments")

df = pd.DataFrame(all_comments)

Path("data/raw").mkdir(parents=True, exist_ok=True)

df.to_csv(
    "data/raw/instagram_comments_complete.csv",
    index=False,
    encoding="utf-8-sig"
)

print(f"Total collected comments: {len(df)}")
print("CSV file saved successfully!")