import requests

HEADERS = {
    "User-Agent": "mtg-price-pipeline/1.0",
    "Accept": "application/json",
}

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