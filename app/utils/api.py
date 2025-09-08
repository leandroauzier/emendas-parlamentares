import os
import requests

API_KEY = os.getenv("TRANSPARENCIA_API_KEY")
BASE_URL = "https://api.portaldatransparencia.gov.br/api-de-dados"

def fetch_emendas(ano=2024, pagina=1):
    headers = {"chave-api-dados": API_KEY}
    params = {"ano": ano, "pagina": pagina}
    url = f"{BASE_URL}/emendas"

    r = requests.get(url, headers=headers, params=params)
    r.raise_for_status()
    return r.json()

def fetch_documentos(codigo_emenda):
    headers = {"chave-api-dados": API_KEY}
    url = f"{BASE_URL}/emendas/documentos/{codigo_emenda}"

    r = requests.get(url, headers=headers)
    r.raise_for_status()
    return r.json()
