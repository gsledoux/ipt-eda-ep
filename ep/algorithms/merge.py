# Merge sort.

from ep.domain.registro import compara_auditoria
from ep.structures.vetor import copia_registros


def ordenar(lista):
    vetor = copia_registros(lista)
    contadores = {"comparacoes": 0, "movimentacoes": 0}

    def merge(esq, dir, ini, meio, fim):
        i = ini
        j = meio + 1
        k = ini
        while i <= meio and j <= fim:
            contadores["comparacoes"] = contadores["comparacoes"] + 1
            if compara_auditoria(esq[i], dir[j]) <= 0:
                vetor[k] = esq[i]
                i = i + 1
            else:
                vetor[k] = dir[j]
                j = j + 1
            contadores["movimentacoes"] = contadores["movimentacoes"] + 1
            k = k + 1
        while i <= meio:
            vetor[k] = esq[i]
            contadores["movimentacoes"] = contadores["movimentacoes"] + 1
            i = i + 1
            k = k + 1
        while j <= fim:
            vetor[k] = dir[j]
            contadores["movimentacoes"] = contadores["movimentacoes"] + 1
            j = j + 1
            k = k + 1

    def merge_sort(ini, fim):
        if ini >= fim:
            return
        meio = (ini + fim) // 2
        merge_sort(ini, meio)
        merge_sort(meio + 1, fim)
        esq = vetor[:]
        dir = vetor[:]
        merge(esq, dir, ini, meio, fim)

    if len(vetor) > 0:
        merge_sort(0, len(vetor) - 1)
    return vetor, contadores["comparacoes"], contadores["movimentacoes"]