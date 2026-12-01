# BFS no grafo — usa nossa fila.

from ep.structures.fila import Fila


def buscar(grafo, inicio, destino):
    if inicio not in grafo.vertices():
        return [], None
    fila = Fila()
    fila.enqueue(inicio)
    visitados = {inicio: True}
    pai = {inicio: None}
    ordem = []

    while not fila.vazia():
        u = fila.dequeue()
        ordem.append(u)
        if u == destino:
            break
        for v in grafo.vizinhos(u):
            if v not in visitados:
                visitados[v] = True
                pai[v] = u
                fila.enqueue(v)

    caminho = _caminho(pai, destino, inicio)
    return ordem, caminho


def _caminho(pai, destino, inicio):
    if destino not in pai:
        return None
    lista = []
    atual = destino
    while atual is not None:
        lista.append(atual)
        atual = pai.get(atual)
    lista.reverse()
    if lista[0] != inicio:
        return None
    return lista