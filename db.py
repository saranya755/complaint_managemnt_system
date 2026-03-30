import psycopg2
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")  # FORCE LOAD

def get_connection():
    print("HOST:", os.getenv("DB_HOST"))  # DEBUG
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=os.getenv("DB_PORT")
    )