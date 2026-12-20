-- Valstu tabula
CREATE TABLE IF NOT EXISTS countries (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    region VARCHAR(100) NOT NULL
);

-- Pārgājienu taku un kalnu virsotņu tabula
CREATE TABLE IF NOT EXISTS locations (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    country_id INTEGER NOT NULL REFERENCES countries(id),
    name VARCHAR(150) NOT NULL,
    type VARCHAR(20) NOT NULL,
    mountain_range VARCHAR(100),
    nearest_town VARCHAR(100),
    elevation_m INTEGER,
    distance_km NUMERIC(6,2),
    difficulty VARCHAR(20),
    description TEXT NOT NULL,
    source_url TEXT,
    -- Novērš objektu dublēšanos
UNIQUE (country_id, name, type),

    -- Datu validācijas nosacījumi
    CHECK (type IN ('trail', 'peak')),
    CHECK (elevation_m > 0),
    CHECK (distance_km > 0),
    CHECK (difficulty IN ('easy', 'medium', 'hard'))
);