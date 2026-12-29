import gzip
import json
from decimal import Decimal

# Load every printing from the bulk file
cards = []
with gzip.open("data/raw/default_cards_2026-12-29.jsonl.gz", "rt", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            cards.append(json.loads(line))

print(len(cards))

# 1. Every Lightning Bolt printing and its price
for card in cards:
    if card["name"] == "Lightning Bolt":
        print(card["set_name"], card["prices"]["usd"])

# 2. How many printings have no USD price?
missing = 0
for card in cards:
    if card["prices"].get("usd") is None:
        missing += 1

print("No USD price:", missing)
print(f"Percent missing: {missing / len(cards) * 100:.1f}%")

# 3. Most expensive printing with a known USD price
highest_price = Decimal("0")
most_expensive = None

for card in cards:
    price_text = card["prices"].get("usd")
    if price_text is None:
        continue

    price = Decimal(price_text)
    if price > highest_price:
        highest_price = price
        most_expensive = card

print(most_expensive["name"], most_expensive["set_name"], highest_price)

# 4. Why didn't Alpha or Beta Black Lotus win? They have no USD price
for card in cards:
    if card["name"] == "Black Lotus":
        print(card["set_name"], card["prices"])