import os
import psycopg2

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("POSTGRES_PORT"),
    "dbname": os.getenv("POSTGRES_DB"),
    "user": os.getenv("POSTGRES_USER"),
    "password": os.getenv("POSTGRES_PASSWORD"),
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)
