from utils.db import get_connection
from utils.api import fetch_emendas
from utils.parsers import parse_money_to_int
from utils.logger import logger


def insert_emendas(data):
    conn = get_connection()
    cur = conn.cursor()
    inserted_count = 0

    for item in data:
        try:
            cur.execute("""
                INSERT INTO emendas (
                    codigoEmenda, ano, tipoEmenda, autor, nomeAutor,
                    numeroEmenda, localidadeDoGasto, funcao, subfuncao,
                    valorEmpenhado, valorLiquidado, valorPago,
                    valorRestoInscrito, valorRestoCancelado, valorRestoPago
                )
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (codigoEmenda, ano) DO NOTHING;
            """, (
                item.get("codigoEmenda"),
                int(item.get("ano")) if item.get("ano") else None,
                item.get("tipoEmenda"),
                item.get("autor"),
                item.get("nomeAutor"),
                item.get("numeroEmenda"),
                item.get("localidadeDoGasto"),
                item.get("funcao"),
                item.get("subfuncao"),
                parse_money_to_int(item.get("valorEmpenhado")),
                parse_money_to_int(item.get("valorLiquidado")),
                parse_money_to_int(item.get("valorPago")),
                parse_money_to_int(item.get("valorRestoInscrito")),
                parse_money_to_int(item.get("valorRestoCancelado")),
                parse_money_to_int(item.get("valorRestoPago")),
            ))
            if cur.rowcount > 0:
                inserted_count += 1
        except Exception as e:
            logger.error(f"Falha ao inserir emenda {item.get('codigoEmenda')} ano {item.get('ano')}: {e}")

    conn.commit()
    cur.close()
    conn.close()
    return inserted_count


def contar_emendas():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM emendas;")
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
            dados = fetch_emendas(ano=ano, pagina=pagina)
        except Exception as e:
            logger.error(f"Falha ao buscar página {pagina}: {e}")
            break

        if not dados:
            break

        novos = insert_emendas(dados)
        total_processados += len(dados)
        total_inseridos_execucao += novos
        logger.info(f"Página {pagina}: {len(dados)} emendas processadas | {novos} inseridas novas.")
        pagina += 1

    logger.info("\n✅ Extração de emendas finalizada.")
    logger.info(f"📌 Total processado da API: {total_processados}")
    logger.info(f"📌 Novos inseridos nesta execução: {total_inseridos_execucao}")
    logger.info(f"📌 Total final no banco: {contar_emendas()}")
