from flask import Flask, render_template, request
from db import get_connection

app = Flask(__name__)


# Sākumlapa ar meklēšanu un filtrēšanu
@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    country = request.args.get("country", "")
    location_type = request.args.get("type", "")

    query = """
        SELECT
            l.id,
            l.name,
            l.type,
            c.name AS country,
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

    # Meklēšana pēc nosaukuma
    if search:
        query += " AND l.name ILIKE %s"
        params.append(f"%{search}%")

    # Filtrēšana pēc valsts
    if country:
        query += " AND c.name = %s"
        params.append(country)

    # Filtrēšana pēc objekta veida
    if location_type:
        query += " AND l.type = %s"
        params.append(location_type)

    query += " ORDER BY c.name, l.name"

    with get_connection() as conn:
        locations = conn.execute(query, params).fetchall()

        countries = conn.execute("""
            SELECT name
            FROM countries
            ORDER BY name
        """).fetchall()

    return render_template(
        "index.html",
        locations=locations,
        countries=countries,
        search=search,
        country=country,
        location_type=location_type
    )


# Palaiž Flask izstrādes serveri
if __name__ == "__main__":
    app.run(debug=True)