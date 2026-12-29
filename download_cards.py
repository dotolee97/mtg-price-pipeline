from datetime import date
from pathlib import Path

import requests

HEADERS = {
    "User-Agent": "mtg-price-pipeline/1.0",
    "Accept": "application/json",
}

# Find the file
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

# Download the file
folder = Path("data/raw")
folder.mkdir(parents=True, exist_ok=True)
file_path = folder / f"default_cards_{date.today()}.jsonl.gz"

# Check if the file already exists
if file_path.exists():
    print(f"Already downloaded: {file_path}")
    raise SystemExit

# Download to a temporary file first, then rename it to the final name    
temp_path = folder / f"{file_path.name}.part"

with requests.get(default_cards["jsonl_download_uri"], headers=HEADERS, timeout=30, stream=True) as download:
    download.raise_for_status()
    with open(temp_path, "wb") as file:
        for chunk in download.iter_content(chunk_size=1024 * 1024):
            file.write(chunk)

temp_path.replace(file_path)

print(f"Saved to {file_path}")
print(file_path.stat().st_size)