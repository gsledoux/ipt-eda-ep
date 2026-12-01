# Gerar e embaralhar registros fictícios (seed reproduzível).

import random

from ep.domain.registro import Registro


def gerar_lote(seed, quantidade=10):
    rng = random.Random(seed)
    lista = []
    status_opcoes = ["PENDENTE", "CONFERIDO", "DIVERGENTE"]
    for i in range(quantidade):
        hora = rng.randint(8, 18)
        minuto = rng.randint(0, 59)
        segundo = rng.randint(0, 59)
        timestamp = "%02d:%02d:%02d" % (hora, minuto, segundo)
        lista.append(
            Registro(
                id_registro="VR-%04d" % (1000 + i),
                zona=rng.randint(1, 5),
                secao=rng.randint(1, 30),
                opcao=rng.randint(1, 99),
                timestamp=timestamp,
                status=rng.choice(status_opcoes),
            )
        )
    return lista


def embaralhar(lista, seed):
    # Fisher-Yates: mesma seed -> mesma ordem (para testes e relatório).
    rng = random.Random(seed)
    copia = lista[:]
    for i in range(len(copia) - 1, 0, -1):
        j = rng.randint(0, i)
        copia[i], copia[j] = copia[j], copia[i]
    return copia