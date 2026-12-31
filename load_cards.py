import gzip
import json
from pathlib import Path

import psycopg
from dotenv import load_dotenv

load_dotenv()

# Find the newest downloaded file
files = sorted(Path("data/raw").glob("default_cards_*.jsonl.gz"))
latest_file = files[-1]
print(f"Loading {latest_file}")

# Collect each set once, and every printing
sets = {}
printings = []
with gzip.open(latest_file, "rt", encoding="utf-8") as file:
    for line in file:
        if line.strip():
            card = json.loads(line)
            sets[card["set"]] = card["set_name"]
            printings.append((
                card["id"],                 # printing_id
                card["set"],                # set_code
                card["name"],               # name
                card["collector_number"],   # collector_number
                card["rarity"],             # rarity
                card.get("artist"),         # artist
                card["released_at"],        # released_at
            ))

print("Sets found:", len(sets))
print("Printings found:", len(printings))

# Save them to the database (sets first, because printings point to them)
with psycopg.connect() as conn:
    with conn.cursor() as cur:
        cur.executemany(
            """
            INSERT INTO sets (set_code, set_name)
            VALUES (%s, %s)
            ON CONFLICT (set_code) DO NOTHING
            """,
            list(sets.items()),
        )
        cur.executemany(
            """
            INSERT INTO printings (
                printing_id, set_code, name, collector_number,
                rarity, artist, released_at
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (printing_id) DO UPDATE SET
                set_code = EXCLUDED.set_code,
                name = EXCLUDED.name,
                collector_number = EXCLUDED.collector_number,
                rarity = EXCLUDED.rarity,
                artist = EXCLUDED.artist,
                released_at = EXCLUDED.released_at
            """,
            printings,
        )

print("Done")