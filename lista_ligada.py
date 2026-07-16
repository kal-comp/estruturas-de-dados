"""
Implementação de uma Fila (Queue) usando collections.deque como
armazenamento interno (mais eficiente que lista para remover do início).

Uma fila segue a lógica FIFO (First In, First Out): o primeiro elemento
que entra é o primeiro a sair. Pense em uma fila de banco: quem chega
primeiro é atendido primeiro.

Operações principais:
- enfileirar (enqueue): adiciona um elemento no final da fila
- desenfileirar (dequeue): remove e retorna o elemento do início da fila
- frente (front): olha o elemento da frente sem remover
- esta_vazia: verifica se a fila está vazia
"""

from collections import deque


class Fila:
    def __init__(self):
        self._itens = deque()

    def enfileirar(self, valor):
        """Adiciona um valor no final da fila."""
        self._itens.append(valor)

    def desenfileirar(self):
        """Remove e retorna o valor da frente da fila."""
        if self.esta_vazia():
            raise IndexError("Não é possível desenfileirar: a fila está vazia.")
        return self._itens.popleft()

    def frente(self):
        """Retorna o valor da frente sem removê-lo."""
        if self.esta_vazia():
            raise IndexError("A fila está vazia.")
        return self._itens[0]

    def esta_vazia(self):
        return len(self._itens) == 0

    def tamanho(self):
        return len(self._itens)

    def __str__(self):
        return " -> ".join(str(item) for item in self._itens) or "(vazia)"


if __name__ == "__main__":
    # Pequeno teste manual da estrutura
    fila = Fila()
    fila.enfileirar("A")
    fila.enfileirar("B")
    fila.enfileirar("C")
    print("Fila:", fila)
    print("Frente:", fila.frente())
    print("Desenfileirou:", fila.desenfileirar())
    print("Fila após desenfileirar:", fila)