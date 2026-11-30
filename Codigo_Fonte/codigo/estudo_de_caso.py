"""Estudo de caso: ordenar as notas de uma turma.

Criterio: nota em ordem decrescente (maior nota primeiro). Em caso de empate,
a ordem alfabetica original da lista de chamada deve ser mantida; por isso o
algoritmo escolhido precisa ser estavel (Insertion Sort).
"""

alunos = [  # lista de chamada, em ordem alfabetica
    ("Ana", 8.5), ("Bruno", 6.0), ("Carla", 9.0), ("Daniel", 6.0),
    ("Eduarda", 7.5), ("Felipe", 9.0), ("Gabriela", 5.5), ("Henrique", 7.5),
]


def insertion_sort_notas(registros):
    """Insertion Sort por nota (decrescente); estavel para notas iguais."""
    v = list(registros)
    for i in range(1, len(v)):
        atual = v[i]
        j = i - 1
        # so desloca quando a nota anterior e estritamente MENOR (mantem a estabilidade)
        while j >= 0 and v[j][1] < atual[1]:
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = atual
    return v


if __name__ == "__main__":
    print("Antes (ordem alfabetica):")
    for nome, nota in alunos:
        print(f"  {nome:10s} {nota:4.1f}")
    print("\nDepois (maior nota primeiro):")
    for posicao, (nome, nota) in enumerate(insertion_sort_notas(alunos), 1):
        print(f"  {posicao}. {nome:10s} {nota:4.1f}")
