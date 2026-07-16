"""
Menu interativo no terminal para testar as três estruturas de dados:
Pilha, Fila e Lista Ligada.

Execute com: python menu.py
"""

from pilha import Pilha
from fila import Fila
from lista_ligada import ListaLigada


def menu_pilha():
    pilha = Pilha()
    while True:
        print("\n--- PILHA ---")
        print(f"Conteúdo (topo -> base): {pilha}")
        print("1 - Empilhar")
        print("2 - Desempilhar")
        print("3 - Ver topo")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            valor = input("Valor a empilhar: ")
            pilha.empilhar(valor)
        elif opcao == "2":
            try:
                print("Removido:", pilha.desempilhar())
            except IndexError as erro:
                print("Erro:", erro)
        elif opcao == "3":
            try:
                print("Topo:", pilha.topo())
            except IndexError as erro:
                print("Erro:", erro)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def menu_fila():
    fila = Fila()
    while True:
        print("\n--- FILA ---")
        print(f"Conteúdo (frente -> fim): {fila}")
        print("1 - Enfileirar")
        print("2 - Desenfileirar")
        print("3 - Ver frente")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            valor = input("Valor a enfileirar: ")
            fila.enfileirar(valor)
        elif opcao == "2":
            try:
                print("Removido:", fila.desenfileirar())
            except IndexError as erro:
                print("Erro:", erro)
        elif opcao == "3":
            try:
                print("Frente:", fila.frente())
            except IndexError as erro:
                print("Erro:", erro)
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def menu_lista_ligada():
    lista = ListaLigada()
    while True:
        print("\n--- LISTA LIGADA ---")
        print(f"Conteúdo: {lista}")
        print("1 - Inserir no final")
        print("2 - Inserir no início")
        print("3 - Remover valor")
        print("4 - Buscar valor")
        print("0 - Voltar")
        opcao = input("Escolha: ")

        if opcao == "1":
            valor = input("Valor a inserir no final: ")
            lista.inserir_final(valor)
        elif opcao == "2":
            valor = input("Valor a inserir no início: ")
            lista.inserir_inicio(valor)
        elif opcao == "3":
            valor = input("Valor a remover: ")
            removido = lista.remover(valor)
            print("Removido com sucesso!" if removido else "Valor não encontrado.")
        elif opcao == "4":
            valor = input("Valor a buscar: ")
            encontrado = lista.buscar(valor)
            print("Encontrado!" if encontrado else "Não encontrado.")
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def main():
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1 - Testar Pilha")
        print("2 - Testar Fila")
        print("3 - Testar Lista Ligada")
        print("0 - Sair")
        opcao = input("Escolha uma estrutura: ")

        if opcao == "1":
            menu_pilha()
        elif opcao == "2":
            menu_fila()
        elif opcao == "3":
            menu_lista_ligada()
        elif opcao == "0":
            print("Até mais!")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()