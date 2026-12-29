from datetime import date
from pathlib import Path

import requests

HEADERS = {
    "User-Agent": "mtg-price-pipeline/1.0",
    "Accept": "application/json",
}

# find the file
response = requests.get(
    "https://api.scryfall.com/bulk-data",
    headers=HEADERS,
    timeout=30,
)
response.raise_for_status()
bulk = response.json()

default_cards = None
for entry in bulk["data"]:
    if entry["type"] == "default_cards":
        default_cards = entry
        break

if default_cards is None:
    raise RuntimeError("Could not find default_cards in the bulk data list")

print(default_cards["jsonl_download_uri"])
print(default_cards["compressed_size"])

# download the file
folder = Path("data/raw")
folder.mkdir(parents=True, exist_ok=True)
file_path = folder / f"default_cards_{date.today()}.jsonl.gz"

with requests.get(default_cards["jsonl_download_uri"], headers=HEADERS, timeout=30, stream=True) as download:
    download.raise_for_status()
    with open(file_path, "wb") as file:
        for chunk in download.iter_content(chunk_size=1024 * 1024):
            file.write(chunk)

print(f"Saved to {file_path}")
print(file_path.stat().st_size)