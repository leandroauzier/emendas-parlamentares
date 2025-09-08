## Se quiser rodar de novo sem reiniciar tudo, pode usar:
docker compose run --rm app python main.py

## rodar manualmente
docker exec -it python_app bash
python main.py

# Um serviço ETL contínuo (roda em loop) roda a cada 1 hr
    # sh -c "pip install psycopg2-binary && while true; do python main.py; sleep 3600; done"

## Rodar uma query especifica:
docker compose run --rm app python -m <MODULE_NAME>
EX: docker compose run --rm app python -m queries.amapa
