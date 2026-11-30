"""Insertion Sort - ordenacao por insercao."""


def insertion_sort(lista, contador=None):
    """Recebe uma lista e retorna uma nova lista em ordem crescente.

    contador: dicionario opcional {"comparacoes": 0, "trocas": 0}.
    Cada deslocamento de elemento e contado como uma troca (movimentacao).
    """
    v = list(lista)
    for i in range(1, len(v)):
        chave = v[i]  # elemento a ser inserido na parte ja ordenada
        j = i - 1
        while j >= 0:
            if contador is not None:
                contador["comparacoes"] += 1
            if v[j] > chave:
                v[j + 1] = v[j]  # desloca o elemento maior para a direita
                if contador is not None:
                    contador["trocas"] += 1
                j -= 1
            else:
                break
        v[j + 1] = chave
    return v
