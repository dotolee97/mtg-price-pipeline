CREATE TABLE sets (
    set_code  TEXT PRIMARY KEY,
    set_name  TEXT NOT NULL
);

CREATE TABLE printings (
    printing_id         UUID PRIMARY KEY,
    set_code            TEXT NOT NULL REFERENCES sets (set_code),
    name                TEXT NOT NULL,
    collector_number    TEXT NOT NULL,
    rarity              TEXT NOT NULL,
    artist              TEXT,
    released_at         DATE
);

CREATE TABLE prices (
    printing_id         UUID NOT NULL REFERENCES printings (printing_id),
    price_date          DATE NOT NULL,
    usd                 NUMERIC(10, 2),
    usd_foil            NUMERIC(10, 2),
    usd_etched          NUMERIC(10, 2),
    eur                 NUMERIC(10, 2),
    eur_foil            NUMERIC(10, 2),
    tix                 NUMERIC(10, 2),
    PRIMARY KEY (printing_id, price_date)
);