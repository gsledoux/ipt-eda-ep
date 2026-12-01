# Bubble sort.

from ep.domain.registro import compara_auditoria
from ep.structures.vetor import copia_registros


def ordenar(lista):
    vetor = copia_registros(lista)
    comparacoes = 0
    movimentacoes = 0
    n = len(vetor)
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            comparacoes = comparacoes + 1
            if compara_auditoria(vetor[j], vetor[j + 1]) > 0:
                aux = vetor[j]
                vetor[j] = vetor[j + 1]
                vetor[j + 1] = aux
                movimentacoes = movimentacoes + 1
    return vetor, comparacoes, movimentacoes