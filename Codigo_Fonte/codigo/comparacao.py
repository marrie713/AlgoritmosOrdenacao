"""Comparacao experimental: tempo, comparacoes e trocas.

Todos os algoritmos recebem exatamente os mesmos dados (sementes fixas).
O tempo informado e a mediana de 5 execucoes.
"""
import json
import random
import statistics
import time

from bubble_sort import bubble_sort
from insertion_sort import insertion_sort
from selection_sort import selection_sort
from merge_sort import merge_sort

ALGORITMOS = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
    "Merge Sort": merge_sort,
}
TAMANHOS = [1000, 2000, 4000]
REPETICOES = 5


def gerar(situacao, n):
    r = random.Random(2024 + n)
    if situacao == "Aleatória":
        return [r.randint(0, 100000) for _ in range(n)]
    if situacao == "Ordenada":
        return list(range(n))
    if situacao == "Inversa":
        return list(range(n, 0, -1))
    if situacao == "Repetidos":
        return [r.randint(0, 20) for _ in range(n)]
    raise ValueError(situacao)


def main():
    resultados = []
    for n in TAMANHOS:
        for situacao in ["Aleatória", "Ordenada", "Inversa", "Repetidos"]:
            dados = gerar(situacao, n)
            for nome, funcao in ALGORITMOS.items():
                contador = {"comparacoes": 0, "trocas": 0}
                saida = funcao(dados, contador)
                assert saida == sorted(dados)
                tempos = []
                for _ in range(REPETICOES):
                    t0 = time.perf_counter()
                    funcao(dados)
                    tempos.append(time.perf_counter() - t0)
                resultados.append({
                    "n": n, "situacao": situacao, "algoritmo": nome,
                    "tempo_ms": round(statistics.median(tempos) * 1000, 2),
                    "comparacoes": contador["comparacoes"],
                    "trocas": contador["trocas"],
                })
                print(resultados[-1])
    with open("resultados.json", "w", encoding="utf-8") as f:
        json.dump(resultados, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
