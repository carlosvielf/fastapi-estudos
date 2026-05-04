import requests
import json

API_URL = "http://127.0.0.1:8000"

def tratar_resposta(resp: requests.Response):
    """Imprimir de forma amigável a resposta da API, tratando erros."""
    try:
        data = resp.json()
    except ValueError:
        print(f"\nStatus: {resp.status_code}")
        print("Resposta sem formato JSON.")
        print(resp.text)
        return
    
    if resp.status_code >= 400:
        print(f"\n Erro ({resp.status_code})")
        print(json.dumps(data, indent=4, ensure_ascii=False))
    print(json.dumps(data, indent=4, ensure_ascii=False))

def listar_livros():
    resp = requests.get(f"{API_URL}/livros")
    print("\n Listar Livros:")
    tratar_resposta(resp)

def obter_livro():
    livro_id = input("UUID do livro: ").strip()
    resp = requests.get(f"{API_URL}/livros/{livro_uuid}")
    print("\Detalhes do Livro:")
    tratar_resposta(resp)


def menu():
    while True:
        print("\n=== CLIENTE API DE LIVROS ===")
        print("1. Listar livros")
        print("2. Obter livro por ID")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            listar_livros()
        elif opcao == "2":
            obter_livro()
        elif opcao == "0":
            print("Encarrando cliente ...")
            break
if __name__ =="__main__":
    menu()