from queries.base import run_query

def emendas_amapa_2024():
    sql = """
        SELECT
            codigoEmenda,
            ano,
            nomeAutor,
            localidadeDoGasto,
            valorEmpenhado,
            valorLiquidado,
            valorPago
        FROM emendas
        WHERE ano = 2024
          AND (nomeAutor ILIKE '%AP%' OR localidadeDoGasto ILIKE '%Amapá%');
    """
    return run_query(sql)

if __name__ == "__main__":
    emendas_amapa_2024()
