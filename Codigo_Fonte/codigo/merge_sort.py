"""Merge Sort - ordenacao por divisao e conquista."""


def merge_sort(lista, contador=None):
    """Recebe uma lista e retorna uma nova lista em ordem crescente.

    contador: dicionario opcional {"comparacoes": 0, "trocas": 0}.
    No Merge Sort, cada elemento copiado durante a intercalacao
    e contado como uma movimentacao (campo "trocas").
    """
    if len(lista) <= 1:
        return list(lista)
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio], contador)
    direita = merge_sort(lista[meio:], contador)
    return _intercalar(esquerda, direita, contador)


def _intercalar(esquerda, direita, contador):
    """Junta duas listas ordenadas em uma unica lista ordenada."""
    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if contador is not None:
            contador["comparacoes"] += 1
            contador["trocas"] += 1
        # "<=" mantem a ordem original de iguais (estabilidade)
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    restantes = esquerda[i:] + direita[j:]
    if contador is not None:
        contador["trocas"] += len(restantes)
    resultado.extend(restantes)
    return resultado
