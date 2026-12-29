import requests

HEADERS = {
    "User-Agent": "mtg-price-pipeline/1.0",
    "Accept": "application/json",
}

response = requests.get(
    "https://api.scryfall.com/cards/named",
    params={"exact": "Lightning Bolt"},
    headers=HEADERS,
    timeout=30,
)
response.raise_for_status()

card = response.json()

print(card["name"])
print(card["set_name"])
print(card["rarity"])
print(card["prices"]["usd"])