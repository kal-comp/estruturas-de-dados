"""
Implementação de uma Pilha (Stack) usando lista Python como armazenamento interno.

Uma pilha segue a lógica LIFO (Last In, First Out): o último elemento
que entra é o primeiro a sair. Pense em uma pilha de pratos: você só
consegue tirar o prato de cima.

Operações principais:
- empilhar (push): adiciona um elemento no topo
- desempilhar (pop): remove e retorna o elemento do topo
- topo (peek): olha o elemento do topo sem remover
- esta_vazia: verifica se a pilha está vazia
"""


class Pilha:
    def __init__(self):
        self._itens = []

    def empilhar(self, valor):
        """Adiciona um valor no topo da pilha."""
        self._itens.append(valor)

    def desempilhar(self):
        """Remove e retorna o valor do topo da pilha."""
        if self.esta_vazia():
            raise IndexError("Não é possível desempilhar: a pilha está vazia.")
        return self._itens.pop()

    def topo(self):
        """Retorna o valor do topo sem removê-lo."""
        if self.esta_vazia():
            raise IndexError("A pilha está vazia.")
        return self._itens[-1]

    def esta_vazia(self):
        return len(self._itens) == 0

    def tamanho(self):
        return len(self._itens)

    def __str__(self):
        # Mostra do topo para a base, como uma pilha visualmente
        return " -> ".join(str(item) for item in reversed(self._itens)) or "(vazia)"


if __name__ == "__main__":
    # Pequeno teste manual da estrutura
    pilha = Pilha()
    pilha.empilhar(1)
    pilha.empilhar(2)
    pilha.empilhar(3)
    print("Pilha:", pilha)
    print("Topo:", pilha.topo())
    print("Desempilhou:", pilha.desempilhar())
    print("Pilha após desempilhar:", pilha)