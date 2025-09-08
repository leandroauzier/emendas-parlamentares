from datetime import datetime

def parse_money_to_int(value):
    if not value:
        return None
    clean = value.replace(".", "").replace(",", ".")
    try:
        return int(round(float(clean) * 100))  # guarda em centavos
    except ValueError:
        print(f"[WARN] Não consegui converter '{value}'")
        return None

def parse_date(value):
    if not value:
        return None
    try:
        # tenta converter do formato brasileiro
        return datetime.strptime(value, "%d/%m/%Y").date()
    except ValueError:
        try:
            # fallback caso venha em ISO já
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            print(f"[WARN] Não consegui converter data: {value}")
            return None
