def insert_documentos(data):
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    inserted_count = 0

    for item in data:
        cur.execute("""
            INSERT INTO documentos (
                id, data, fase,
                codigoDocumento, codigoDocumentoResumido,
                especieTipo, tipoEmenda
            )
            VALUES (%s,%s,%s,%s,%s,%s,%s)
            ON CONFLICT (id) DO NOTHING;
        """, (
            int(item.get("id")) if item.get("id") else None,
            item.get("data"),  # se vier como string 'YYYY-MM-DD' o Postgres converte
            item.get("fase"),
            item.get("codigoDocumento"),
            item.get("codigoDocumentoResumido"),
            item.get("especieTipo"),
            item.get("tipoEmenda"),
        ))

        if cur.rowcount > 0:
            inserted_count += 1

    print(f"[LOG] Documentos retornados: {len(data)} | Inseridos: {inserted_count}")
    conn.commit()
    cur.close()
    conn.close()
