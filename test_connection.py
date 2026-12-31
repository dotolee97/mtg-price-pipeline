import psycopg
from dotenv import load_dotenv

load_dotenv()

with psycopg.connect() as conn:
    row = conn.execute("SELECT COUNT(*) FROM printings").fetchone()
    print("Printings in database:", row[0])