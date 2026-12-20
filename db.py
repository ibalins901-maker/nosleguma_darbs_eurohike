import os
import psycopg
from dotenv import load_dotenv
from psycopg.rows import dict_row

# Ielādē vides mainīgos
load_dotenv()


# Izveido savienojumu ar PostgreSQL datubāzi
def get_connection():

    database_url = os.getenv("DATABASE_URL")

    # Savienojums Render platformā
    if database_url:
        return psycopg.connect(
            database_url,
            row_factory=dict_row
        )

    # Savienojums lokālajā vidē
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        row_factory=dict_row
    )