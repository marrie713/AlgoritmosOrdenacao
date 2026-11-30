"""Bubble Sort - ordenacao por trocas de elementos vizinhos."""


def bubble_sort(lista, contador=None):
    """Recebe uma lista e retorna uma nova lista em ordem crescente.

    contador: dicionario opcional {"comparacoes": 0, "trocas": 0}
    que e atualizado durante a execucao.
    """
    v = list(lista)  # copia, para nao alterar a lista original
    n = len(v)
    for i in range(n - 1):
        houve_troca = False
        # a cada passada, o maior elemento restante "sobe" para o fim
        for j in range(n - 1 - i):
            if contador is not None:
                contador["comparacoes"] += 1
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                houve_troca = True
                if contador is not None:
                    contador["trocas"] += 1
        if not houve_troca:  # nenhuma troca: a lista ja esta ordenada
            break
    return v
