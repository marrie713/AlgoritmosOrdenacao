"""Testes de corretude dos quatro algoritmos."""
import random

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


def casos_de_teste():
    aleatoria = random.Random(42)
    grande = [aleatoria.randint(0, 10000) for _ in range(1000)]
    return [
        ("Lista pequena desordenada", [8, 3, 6, 1, 5]),
        ("Lista ja ordenada", [1, 2, 3, 4, 5]),
        ("Lista decrescente", [9, 7, 5, 3, 1]),
        ("Lista com valores repetidos", [4, 2, 7, 2, 4, 1, 7, 4]),
        ("Lista com 1.000 elementos aleatorios", grande),
    ]


def main():
    todos_ok = True
    for titulo, dados in casos_de_teste():
        esperado = sorted(dados)
        print(f"\n{titulo} ({len(dados)} elementos)")
        if len(dados) <= 10:
            print("  Entrada:", dados)
        for nome, funcao in ALGORITMOS.items():
            saida = funcao(dados)
            ok = saida == esperado
            todos_ok = todos_ok and ok
            if len(dados) <= 10:
                print(f"  {nome:15s} -> {saida}  {'OK' if ok else 'ERRO'}")
            else:
                print(f"  {nome:15s} -> {'OK' if ok else 'ERRO'}")
    print("\nResultado geral:", "todos os testes passaram" if todos_ok else "HA ERROS")


if __name__ == "__main__":
    main()
