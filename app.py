import os
import secrets
from functools import wraps
from flask import Flask, render_template, request, abort, redirect, url_for, Response
from flask_wtf.csrf import CSRFProtect
from db import get_connection
from decimal import Decimal, InvalidOperation
from psycopg.errors import UniqueViolation

app = Flask(__name__)

# CSRF aizsardzības konfigurācija
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
csrf = CSRFProtect(app)
# Aizsargā datu pievienošanu un rediģēšanu
def admin_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        username = os.getenv("ADMIN_USERNAME", "admin")
        password = os.getenv("ADMIN_PASSWORD")

        if not password:
            return "Administratora piekļuve nav konfigurēta.", 503

        auth = request.authorization

        if (
            auth
            and auth.type == "basic"
            and secrets.compare_digest(
                (auth.username or "").encode(),
                username.encode()
            )
            and secrets.compare_digest(
                (auth.password or "").encode(),
                password.encode()
            )
        ):
            return func(*args, **kwargs)

        return Response(
            "Nepieciešama administratora autentifikācija.",
            401,
            {"WWW-Authenticate": 'Basic realm="EuroHike"'}
        )

    return wrapper

# Pārbauda lietotāja ievadītos datus
def validate_location(data):
    errors = []

    # Objekta nosaukums
    if not data.get("name", "").strip():
        errors.append("Objekta nosaukums ir obligāts.")

    # Valsts
    if not data.get("country_id", "").isdigit():
        errors.append("Izvēlies valsti.")

    # Objekta veids
    if data.get("type") not in ("trail", "peak"):
        errors.append("Izvēlies derīgu objekta veidu.")

    # Apraksts
    if not data.get("description", "").strip():
        errors.append("Objekta apraksts ir obligāts.")

    # Augstums
    if data.get("elevation_m"):
        try:
            elevation = int(data["elevation_m"])

            if elevation <= 0 or elevation > 2147483647:
                errors.append("Augstumam jābūt pozitīvam un derīgā diapazonā.")

        except ValueError:
            errors.append("Augstumam jābūt veselam skaitlim.")

    # Distance
    if data.get("distance_km"):
        try:
            distance = Decimal(data["distance_km"])

            if not distance.is_finite() or not (0 < distance <= 9999.99):
                errors.append("Distancei jābūt no 0,01 līdz 9999,99 km.")
            elif distance < Decimal("0.01"):
                errors.append("Minimālā distance ir 0,01 km.")

        except InvalidOperation:
            errors.append("Distancei jābūt skaitlim.")

    # Sarežģītība
    if data.get("difficulty", "") not in ("", "easy", "medium", "hard"):
        errors.append("Izvēlies derīgu sarežģītības līmeni.")

    # Teksta lauku garums
    limits = {
        "name": 150,
        "mountain_range": 100,
        "nearest_town": 100
    }

    for field, limit in limits.items():
        if len(data.get(field, "")) > limit:
            errors.append(f"Lauks {field} nedrīkst pārsniegt {limit} rakstzīmes.")

    # Informācijas avota saite
    source_url = data.get("source_url", "").strip()

    if source_url and not source_url.startswith(("https://", "http://")):
        errors.append("Avota saitei jāsākas ar https:// vai http://.")
            # Obligātie lauki atkarībā no objekta veida
    if data.get("type") == "peak":
        if not data.get("elevation_m", "").strip():
            errors.append("Kalnu virsotnei jānorāda augstums.")

    if data.get("type") == "trail":
        if not data.get("distance_km", "").strip():
            errors.append("Pārgājienu takai jānorāda distance.")

    return errors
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

# Objekta detalizētais skats
@app.route("/location/<int:location_id>")
def detail(location_id):
    with get_connection() as conn:
        location = conn.execute("""
            SELECT
                l.*,
                c.name AS country
            FROM locations l
            JOIN countries c ON l.country_id = c.id
            WHERE l.id = %s
        """, (location_id,)).fetchone()

    if location is None:
        abort(404, description="Objekts nav atrasts.")

    return render_template("detail.html", location=location)
# Sagatavo formas datus saglabāšanai datubāzē
def location_values(data):
    return (
        int(data["country_id"]),
        data["name"].strip(),
        data["type"],
        data.get("mountain_range", "").strip() or None,
        data.get("nearest_town", "").strip() or None,
        int(data["elevation_m"]) if data.get("elevation_m") else None,
        Decimal(data["distance_km"]) if data.get("distance_km") else None,
        data.get("difficulty") or None,
        data["description"].strip(),
        data.get("source_url", "").strip() or None
    )


# Jauna objekta pievienošana
@app.route("/location/add", methods=["GET", "POST"])
@admin_required
def add_location():
    errors = []
    data = {}

    with get_connection() as conn:
        countries = conn.execute("""
            SELECT id, name
            FROM countries
            ORDER BY name
        """).fetchall()

    if request.method == "POST":
        data = request.form.to_dict()
        errors = validate_location(data)

        if data.get("country_id") not in [
            str(c["id"]) for c in countries
        ]:
            errors.append("Izvēlētā valsts neeksistē.")

        if not errors:
            try:
                with get_connection() as conn:
                    result = conn.execute("""
                        INSERT INTO locations (
                            country_id, name, type,
                            mountain_range, nearest_town,
                            elevation_m, distance_km,
                            difficulty, description, source_url
                        )
                        VALUES (
                            %s, %s, %s, %s, %s,
                            %s, %s, %s, %s, %s
                        )
                        RETURNING id
                    """, location_values(data)).fetchone()

                return redirect(url_for(
                    "detail", location_id=result["id"]
                ))

            except UniqueViolation:
                errors.append("Šāds objekts jau eksistē.")

    return render_template(
        "form.html",
        countries=countries,
        data=data,
        errors=errors,
        title="Pievienot objektu"
    ), 400 if errors else 200


# Esoša objekta rediģēšana
@app.route("/location/<int:location_id>/edit", methods=["GET", "POST"])
@admin_required
def edit_location(location_id):
    errors = []

    with get_connection() as conn:
        location = conn.execute("""
            SELECT *
            FROM locations
            WHERE id = %s
        """, (location_id,)).fetchone()

        countries = conn.execute("""
            SELECT id, name
            FROM countries
            ORDER BY name
        """).fetchall()

    if location is None:
        abort(404, description="Objekts nav atrasts.")

    data = location

    if request.method == "POST":
        data = request.form.to_dict()
        errors = validate_location(data)

        if data.get("country_id") not in [
            str(c["id"]) for c in countries
        ]:
            errors.append("Izvēlētā valsts neeksistē.")

        if not errors:
            try:
                with get_connection() as conn:
                    conn.execute("""
                        UPDATE locations
                        SET country_id = %s,
                            name = %s,
                            type = %s,
                            mountain_range = %s,
                            nearest_town = %s,
                            elevation_m = %s,
                            distance_km = %s,
                            difficulty = %s,
                            description = %s,
                            source_url = %s
                        WHERE id = %s
                    """, location_values(data) + (location_id,))

                return redirect(url_for(
                    "detail", location_id=location_id
                ))

            except UniqueViolation:
                errors.append("Šāds objekts jau eksistē.")

    return render_template(
        "form.html",
        countries=countries,
        data=data,
        errors=errors,
        title="Rediģēt objektu"
    ), 400 if errors else 200
# Jaunas valsts pievienošana
@app.route("/country/add", methods=["GET", "POST"])
@admin_required
def add_country():
    errors = []
    data = {}

    if request.method == "POST":
        data = request.form.to_dict()

        name = data.get("name", "").strip()
        region = data.get("region", "").strip()

        # Datu validācija
        if not name:
            errors.append("Valsts nosaukums ir obligāts.")

        if not region:
            errors.append("Reģions ir obligāts.")

        if len(name) > 100:
            errors.append("Valsts nosaukums ir pārāk garš.")

        if len(region) > 100:
            errors.append("Reģiona nosaukums ir pārāk garš.")

        if not errors:
            try:
                with get_connection() as conn:

                    # Pārbauda, vai valsts jau eksistē
                    existing = conn.execute("""
                        SELECT id
                        FROM countries
                        WHERE LOWER(name) = LOWER(%s)
                    """, (name,)).fetchone()

                    if existing:
                        errors.append("Šāda valsts jau eksistē.")
                    else:
                        conn.execute("""
                            INSERT INTO countries (name, region)
                            VALUES (%s, %s)
                        """, (name, region))

                if not errors:
                    return redirect(url_for("add_location"))

            except UniqueViolation:
                errors.append("Šāda valsts jau eksistē.")

    return render_template(
        "country_form.html",
        data=data,
        errors=errors
    ), 400 if errors else 200
# Palaiž Flask izstrādes serveri
if __name__ == "__main__":
    app.run(debug=False)