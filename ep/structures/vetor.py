# Ajuda para conferir o lote de registros.

from ep.domain.registro import compara_auditoria


def copia_registros(lista):
    return lista[:]


def mesmos_ids(antes, depois):
    ids_antes = sorted([r.id_registro for r in antes])
    ids_depois = sorted([r.id_registro for r in depois])
    return ids_antes == ids_depois


def esta_ordenado_auditoria(lista):
    for i in range(len(lista) - 1):
        if compara_auditoria(lista[i], lista[i + 1]) > 0:
            return False, i
    return True, -1