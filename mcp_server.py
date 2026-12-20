import os
from fastmcp import FastMCP
from db import get_connection

# Izveido EuroHike MCP serveri
mcp = FastMCP("EuroHike")


# Objektu meklēšanas rīks
@mcp.tool()
def find_locations(
    country: str = "",
    location_type: str = "",
    search: str = ""
) -> dict:
    """
    Meklē pārgājienu takas un kalnu virsotnes EuroHike katalogā.

    Izmanto šo rīku, ja lietotājs vēlas atrast objektus
    konkrētā valstī, pēc nosaukuma vai objekta veida.

    country: Valsts nosaukums latviešu valodā.
    location_type: trail - pārgājienu taka, peak - virsotne.
    search: Objekta nosaukums vai tā daļa.
    """

    if location_type not in ("", "trail", "peak"):
        return {
            "error": "Objekta veidam jābūt trail vai peak."
        }

    query = """
        SELECT
            l.id,
            l.name,
            c.name AS country,
            l.type,
            l.mountain_range,
            l.nearest_town,
            l.elevation_m,
            l.distance_km,
            l.difficulty
        FROM locations l
        JOIN countries c ON l.country_id = c.id
        WHERE 1 = 1
    """

    params = []

    # Filtrēšana pēc valsts
    if country.strip():
        query += " AND c.name ILIKE %s"
        params.append(country.strip())

    # Filtrēšana pēc objekta veida
    if location_type:
        query += " AND l.type = %s"
        params.append(location_type)

    # Meklēšana pēc nosaukuma
    if search.strip():
        query += " AND l.name ILIKE %s"
        params.append(f"%{search.strip()}%")

    query += " ORDER BY c.name, l.name"

    with get_connection() as conn:
        locations = conn.execute(query, params).fetchall()

    if not locations:
        return {
            "count": 0,
            "message": "Neviens atbilstošs objekts nav atrasts.",
            "locations": []
        }

    return {
        "count": len(locations),
        "locations": locations
    }
# Detalizētas objekta informācijas iegūšana
@mcp.tool()
def get_location_details(
    name: str,
    country: str = ""
) -> dict:
    """
    Atgriež detalizētu informāciju par konkrētu
    pārgājienu taku vai kalnu virsotni.

    Izmanto šo rīku, ja lietotājs jautā par konkrēta
    objekta augstumu, distanci, sarežģītību,
    atrašanās vietu, aprakstu vai informācijas avotu.

    name: Objekta nosaukums.
    country: Valsts nosaukums latviešu valodā,
    ja nepieciešams precizēt meklēšanu.
    """

    if not name.strip():
        return {
            "error": "Jānorāda objekta nosaukums."
        }

    query = """
        SELECT
            l.id,
            l.name,
            c.name AS country,
            c.region,
            l.type,
            l.mountain_range,
            l.nearest_town,
            l.elevation_m,
            l.distance_km,
            l.difficulty,
            l.description,
            l.source_url
        FROM locations l
        JOIN countries c ON l.country_id = c.id
        WHERE l.name ILIKE %s
    """

    params = [name.strip()]

    if country.strip():
        query += " AND c.name ILIKE %s"
        params.append(country.strip())

    query += " ORDER BY c.name, l.type"

    with get_connection() as conn:
        locations = conn.execute(query, params).fetchall()

    if not locations:
        return {
            "count": 0,
            "message": "Objekts nav atrasts EuroHike katalogā.",
            "locations": []
        }

    return {
        "count": len(locations),
        "locations": locations
    }
    # Augstāko kalnu virsotņu atlase
@mcp.tool()
def highest_peaks(
    limit: int = 3,
    country: str = ""
) -> dict:
    """
    Atlasa augstākās kalnu virsotnes EuroHike katalogā.

    Izmanto šo rīku, ja lietotājs vēlas uzzināt
    augstākās virsotnes vai salīdzināt tās pēc augstuma.

    limit: Atgriežamo virsotņu skaits no 1 līdz 50.
    country: Valsts nosaukums latviešu valodā.
    Ja valsts nav norādīta, atlasa no visa kataloga.
    """

    if not 1 <= limit <= 50:
        return {
            "error": "Virsotņu skaitam jābūt no 1 līdz 50."
        }

    query = """
        SELECT
            l.name,
            c.name AS country,
            l.mountain_range,
            l.nearest_town,
            l.elevation_m
        FROM locations l
        JOIN countries c ON l.country_id = c.id
        WHERE l.type = 'peak'
        AND l.elevation_m IS NOT NULL
    """

    params = []

    # Filtrēšana pēc valsts
    if country.strip():
        query += " AND c.name ILIKE %s"
        params.append(country.strip())

    # Sakārto virsotnes pēc augstuma
    query += " ORDER BY l.elevation_m DESC, l.name LIMIT %s"
    params.append(limit)

    with get_connection() as conn:
        peaks = conn.execute(query, params).fetchall()

    if not peaks:
        return {
            "count": 0,
            "message": "Neviena atbilstoša virsotne nav atrasta.",
            "peaks": []
        }

    return {
        "count": len(peaks),
        "peaks": peaks
    }


# Palaiž MCP serveri
if __name__ == "__main__":
    mcp.run(
        transport="http",
        host=os.getenv("MCP_HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "8000"))
    )