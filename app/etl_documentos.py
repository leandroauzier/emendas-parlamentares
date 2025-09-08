from utils.db import get_connection
from utils.api import fetch_emendas, fetch_documentos
from utils.logger import logger
from utils.parsers import parse_date


def insert_documentos(data):
    conn = get_connection()
    cur = conn.cursor()
    inserted_count = 0

    for item in data:
        try:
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
                parse_date(item.get("data")),
                item.get("fase"),
                item.get("codigoDocumento"),
                item.get("codigoDocumentoResumido"),
                item.get("especieTipo"),
                item.get("tipoEmenda"),
            ))
            if cur.rowcount > 0:
                inserted_count += 1
        except Exception as e:
            logger.error(f"Falha ao inserir documento {item.get('id')}: {e}")

    conn.commit()
    cur.close()
    conn.close()
    return inserted_count


def contar_documentos():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM documentos;")
    total = cur.fetchone()[0]
    cur.close()
    conn.close()
    return total


if __name__ == "__main__":
    ano, pagina = 2024, 1
    total_processados = 0
    total_inseridos_execucao = 0

    while True:
        try:
            emendas = fetch_emendas(ano=ano, pagina=pagina)
        except Exception as e:
            logger.error(f"Falha ao buscar emendas da página {pagina}: {e}")
            break

        if not emendas:
            break

        for emenda in emendas:
            codigo = emenda.get("codigoEmenda")
            if not codigo:
                continue
            try:
                docs = fetch_documentos(codigo)
                if docs:
                    novos = insert_documentos(docs)
                    total_processados += len(docs)
                    total_inseridos_execucao += novos
            except Exception as e:
                 logger.error(f"Falha ao buscar/inserir documentos da emenda {codigo}: {e}")

        logger.info(f"Página {pagina}: {len(emendas)} emendas processadas para documentos.")
        pagina += 1

    total_no_banco = contar_documentos()

    logger.info("✅ Extração de documentos finalizada.")
    logger.info(f"📌 Total processado da API: {total_processados}")
    logger.info(f"📌 Novos inseridos nesta execução: {total_inseridos_execucao}")
    logger.info(f"📌 Total final no banco: {total_no_banco}")
