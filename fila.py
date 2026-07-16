"""
Implementação de uma Lista Ligada Simples (Singly Linked List).

Diferente de uma lista Python comum, aqui cada elemento (nó) guarda
o seu valor e uma referência para o próximo nó. Não existe um bloco
contíguo de memória: os elementos ficam "ligados" uns aos outros.

Operações principais:
- inserir_final: adiciona um valor no final da lista
- inserir_inicio: adiciona um valor no início da lista
- remover: remove a primeira ocorrência de um valor
- buscar: verifica se um valor existe na lista
"""


class No:
    """Representa um nó da lista, contendo um valor e o ponteiro para o próximo."""

    def __init__(self, valor):
        self.valor = valor
        self.proximo = None


class ListaLigada:
    def __init__(self):
        self._cabeca = None
        self._tamanho = 0

    def inserir_final(self, valor):
        """Adiciona um novo nó no final da lista."""
        novo_no = No(valor)
        if self._cabeca is None:
            self._cabeca = novo_no
        else:
            atual = self._cabeca
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo_no
        self._tamanho += 1

    def inserir_inicio(self, valor):
        """Adiciona um novo nó no início da lista."""
        novo_no = No(valor)
        novo_no.proximo = self._cabeca
        self._cabeca = novo_no
        self._tamanho += 1

    def remover(self, valor):
        """Remove a primeira ocorrência do valor. Retorna True se removeu."""
        atual = self._cabeca
        anterior = None

        while atual is not None:
            if atual.valor == valor:
                if anterior is None:
                    self._cabeca = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                self._tamanho -= 1
                return True
            anterior = atual
            atual = atual.proximo

        return False

    def buscar(self, valor):
        """Retorna True se o valor existir na lista."""
        atual = self._cabeca
        while atual is not None:
            if atual.valor == valor:
                return True
            atual = atual.proximo
        return False

    def tamanho(self):
        return self._tamanho

    def __str__(self):
        valores = []
        atual = self._cabeca
        while atual is not None:
            valores.append(str(atual.valor))
            atual = atual.proximo
        return " -> ".join(valores) or "(vazia)"


if __name__ == "__main__":
    # Pequeno teste manual da estrutura
    lista = ListaLigada()
    lista.inserir_final(10)
    lista.inserir_final(20)
    lista.inserir_inicio(5)
    print("Lista:", lista)
    print("Buscar 20:", lista.buscar(20))
    lista.remover(10)
    print("Lista após remover 10:", lista)