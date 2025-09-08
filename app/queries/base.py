import os
import psycopg2

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("POSTGRES_PORT", 5432),
    "dbname": os.getenv("POSTGRES_DB", "emendas"),
    "user": os.getenv("POSTGRES_USER", "leandro"),
    "password": os.getenv("POSTGRES_PASSWORD", "senha123"),
}

def run_query(sql, params=None, limit=1000):
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    if params:
        cur.execute(sql, params)
    else:
        cur.execute(sql)
    rows = cur.fetchall()
    conn.close()

    print(f"[RESULTADO] {len(rows)} linhas retornadas.")
    for r in rows[:limit]:
        print(r)
    return rows
