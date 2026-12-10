import os
import time

# pra colocar cor
os.system("")

# escolha de cores pra ficar mais bonitin
AMARELO = "\033[93m"
VERDE = "\033[92m"
VERMELHO = "\033[91m"
CIANO = "\033[96m"
NEGRITO = "\033[1m"
RESET = "\033[0m"

#pra não ficar voltando
def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

#símbolo do BATMAAAAAAN
def exibir_banner():
    print(f"""{AMARELO}{NEGRITO}
         _,    _   _    ,_
    .o888P     Y8o8Y     Y888o.
   d88888      88888      88888b
  d888888b_  _d88888b_  _d888888b
  8888888888888888888888888888888
  8888888888888888888888888888888
  YJGS8P"Y888P"Y888P"Y888P"Y8888P
   Y888   '8'   Y8P   '8'   888Y
    '8o          V          o8'
      `                     `
   === BATCOMPUTADOR: GIBIS ==={RESET}
""")


# CREATE de Adicionar gibi
def adicionar_gibi(catalogo):
    print(f"\n{CIANO}--- ADICIONAR NOVO GIBI ---{RESET}")
    titulo = input("Título do gibi: ").strip()
    autor = input("Roteirista/Autor: ").strip()
    ano = input("Ano de lançamento: ").strip()

    # gera id pelo último da lista
    novo_id = catalogo[-1]["id"] + 1 if catalogo else 1

    novo_gibi = {
        "id": novo_id,
        "titulo": titulo,
        "autor": autor,
        "ano": ano
    }

    catalogo.append(novo_gibi)
    print(f"\n{VERDE}[✔] '{titulo}' adicionado ao catálogo!{RESET}")
    time.sleep(1.5)


# READ mostrar todos os gibis
def listar_gibis(catalogo):
    print(f"\n{CIANO}--- CATÁLOGO DA BATCAVERNA ---{RESET}")
    if not catalogo:
        print(f"{VERMELHO}Nenhum gibi cadastrado no momento.{RESET}")
        return

    print(f"{AMARELO}{'ID':<4} | {'TÍTULO':<28} | {'AUTOR':<18} | {'ANO':<6}{RESET}")
    print("-" * 64)
    for gibi in catalogo:
        print(f"{gibi['id']:<4} | {gibi['titulo']:<28} | {gibi['autor']:<18} | {gibi['ano']:<6}")


# UPDATE (pra atualizar)
def atualizar_gibi(catalogo):
    listar_gibis(catalogo)
    if not catalogo:
        time.sleep(1.5)
        return

    try:
        id_busca = int(input("\nDigite o ID do gibi que deseja atualizar: "))
    except ValueError:
        print(f"{VERMELHO}[!] ID inválido. Digite apenas números.{RESET}")
        time.sleep(1.5)
        return

    for gibi in catalogo:
        if gibi["id"] == id_busca:
            print(f"\n{AMARELO}Editando '{gibi['titulo']}' (aperte Enter para manter o atual):{RESET}")
            gibi["titulo"] = input(f"Novo título [{gibi['titulo']}]: ").strip() or gibi["titulo"]
            gibi["autor"] = input(f"Novo autor [{gibi['autor']}]: ").strip() or gibi["autor"]
            gibi["ano"] = input(f"Novo ano [{gibi['ano']}]: ").strip() or gibi["ano"]

            print(f"\n{VERDE}[✔] Gibi atualizado com sucesso!{RESET}")
            time.sleep(1.5)
            return

    print(f"{VERMELHO}[!] Gibi com ID {id_busca} não encontrado.{RESET}")
    time.sleep(1.5)


# DELETE removendo gibi
def remover_gibi(catalogo):
    listar_gibis(catalogo)
    if not catalogo:
        time.sleep(1.5)
        return

    try:
        id_busca = int(input("\nDigite o ID do gibi que deseja remover: "))
    except ValueError:
        print(f"{VERMELHO}[!] ID inválido. Digite apenas números.{RESET}")
        time.sleep(1.5)
        return

    for gibi in catalogo:
        if gibi["id"] == id_busca:
            catalogo.remove(gibi)
            print(f"\n{VERDE}[✔] '{gibi['titulo']}' removido do catálogo!{RESET}")
            time.sleep(1.5)
            return

    print(f"{VERMELHO}[!] Gibi com ID {id_busca} não encontrado.{RESET}")
    time.sleep(1.5)


# menu
def main():
    # os gibis que tão no site html já
    catalogo = [
        {"id": 1, "titulo": "Batman: Ano Um", "autor": "Frank Miller", "ano": "1987"},
        {"id": 2, "titulo": "A Piada Mortal", "autor": "Alan Moore", "ano": "1988"},
        {"id": 3, "titulo": "O Cavaleiro das Trevas", "autor": "Frank Miller", "ano": "1986"},
    ]

    while True:
        limpar_tela()
        exibir_banner()
        print(f"{NEGRITO}Escolha uma opção:{RESET}")
        print(f"{AMARELO}[1]{RESET} Cadastrar novo gibi")
        print(f"{AMARELO}[2]{RESET} Listar catálogo")
        print(f"{AMARELO}[3]{RESET} Atualizar gibi")
        print(f"{AMARELO}[4]{RESET} Remover gibi")
        print(f"{AMARELO}[0]{RESET} Desligar Batcomputador")

        opcao = input(f"\n{CIANO}>>> {RESET}").strip()

        if opcao == "1":
            adicionar_gibi(catalogo)
        elif opcao == "2":
            listar_gibis(catalogo)
            input(f"\n{AMARELO}Pressione Enter para voltar ao menu...{RESET}")
        elif opcao == "3":
            atualizar_gibi(catalogo)
        elif opcao == "4":
            remover_gibi(catalogo)
        elif opcao == "0":
            print(f"\n{AMARELO}Encerrando o Batcomputador... Até logo, Cavaleiro das Trevas!{RESET}")
            time.sleep(1.2)
            break
        else:
            print(f"\n{VERMELHO}[!] Opção inválida! Tente novamente.{RESET}")
            time.sleep(1.2)


#pra não dar erro no módulo
if __name__ == "__main__":
    main()