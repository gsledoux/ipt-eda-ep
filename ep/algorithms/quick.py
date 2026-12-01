# Quick sort (pivô no último elemento).

from ep.domain.registro import compara_auditoria
from ep.structures.vetor import copia_registros


def ordenar(lista):
    vetor = copia_registros(lista)
    contadores = {"comparacoes": 0, "movimentacoes": 0}

    def troca(i, j):
        aux = vetor[i]
        vetor[i] = vetor[j]
        vetor[j] = aux
        contadores["movimentacoes"] = contadores["movimentacoes"] + 1

    def particiona(ini, fim):
        pivo = vetor[fim]
        i = ini - 1
        for j in range(ini, fim):
            contadores["comparacoes"] = contadores["comparacoes"] + 1
            if compara_auditoria(vetor[j], pivo) <= 0:
                i = i + 1
                if i != j:
                    troca(i, j)
        troca(i + 1, fim)
        return i + 1

    def quick_sort(ini, fim):
        if ini < fim:
            q = particiona(ini, fim)
            quick_sort(ini, q - 1)
            quick_sort(q + 1, fim)

    if len(vetor) > 0:
        quick_sort(0, len(vetor) - 1)
    return vetor, contadores["comparacoes"], contadores["movimentacoes"]