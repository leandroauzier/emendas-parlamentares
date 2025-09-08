import sys
from queries.consultaAmapaEmendas2024 import emendas_amapa_2024

def menu():
    print("\n📊 MENU DE CONSULTAS")
    print("1. Emendas do Amapá em 2024 (lista bruta)")
    print("0. Sair")

    escolha = input("\nEscolha uma opção: ")

    if escolha == "1":
        emendas_amapa_2024()
    elif escolha == "0":
        print("Encerrando aplicação...")
        sys.exit(0)
    else:
        print("❌ Opção inválida.")

if __name__ == "__main__":
    while True:
        menu()
