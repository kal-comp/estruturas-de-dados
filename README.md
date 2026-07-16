# Estruturas de Dados em Python

Implementação de três estruturas de dados fundamentais — **Pilha**, **Fila** e **Lista Ligada** — feitas do zero em Python, sem uso de bibliotecas prontas para a lógica principal (exceto `deque`, usado apenas como armazenamento interno da fila por eficiência).

Projeto feito para praticar os conceitos vistos na disciplina de Estruturas de Dados do curso de Ciência da Computação (UFF).

## Estruturas implementadas

- **`pilha.py`** — Pilha (Stack), lógica LIFO (*Last In, First Out*). Operações: `empilhar`, `desempilhar`, `topo`, `esta_vazia`.
- **`fila.py`** — Fila (Queue), lógica FIFO (*First In, First Out*). Operações: `enfileirar`, `desenfileirar`, `frente`, `esta_vazia`.
- **`lista_ligada.py`** — Lista Ligada Simples (Singly Linked List), com nós conectados por referências. Operações: `inserir_final`, `inserir_inicio`, `remover`, `buscar`.

## Como executar

Não há dependências externas — só precisa de Python 3 instalado.

Testar uma estrutura isoladamente:

```bash
python pilha.py
python fila.py
python lista_ligada.py
```

Testar todas de forma interativa pelo terminal:

```bash
python menu.py
```

## O que pratiquei com este projeto

- Implementação de estruturas de dados sem depender de bibliotecas prontas
- Diferença entre lógica LIFO e FIFO na prática
- Manipulação de referências/ponteiros em Python (nós da lista ligada)
- Tratamento de erros (ex: tentar desempilhar uma pilha vazia)
- Organização de código em módulos separados

## Possíveis melhorias futuras

- Implementar lista duplamente ligada
- Adicionar testes automatizados com `unittest` ou `pytest`
- Implementar versão genérica com tipagem (`typing.Generic`)

---

Feito por [Kalebe Barreto](https://github.com/kal-comp)
