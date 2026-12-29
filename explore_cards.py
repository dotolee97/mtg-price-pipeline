import gzip
import json

cards = []
with gzip.open("data/raw/default_cards_2026-12-29.jsonl.gz", "rt", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            cards.append(json.loads(line))

print(len(cards))