"""Selection Sort - ordenacao por selecao do menor elemento."""


def selection_sort(lista, contador=None):
    """Recebe uma lista e retorna uma nova lista em ordem crescente.

    contador: dicionario opcional {"comparacoes": 0, "trocas": 0}.
    """
    v = list(lista)
    n = len(v)
    for i in range(n - 1):
        indice_menor = i
        # procura o menor elemento da parte ainda nao ordenada
        for j in range(i + 1, n):
            if contador is not None:
                contador["comparacoes"] += 1
            if v[j] < v[indice_menor]:
                indice_menor = j
        if indice_menor != i:
            v[i], v[indice_menor] = v[indice_menor], v[i]
            if contador is not None:
                contador["trocas"] += 1
    return v
