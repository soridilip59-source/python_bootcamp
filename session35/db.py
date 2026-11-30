import os
import psycopg
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


def get_conn():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise ValueError("DATABASE_URL is missing in .env file")

    return psycopg.connect(database_url)