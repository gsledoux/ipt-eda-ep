# DFS no grafo — recursão.


def buscar(grafo, inicio, destino=None):
    visitados = {}
    ordem = []
    pai = {}

    def visitar(u, pai_anterior):
        visitados[u] = True
        ordem.append(u)
        pai[u] = pai_anterior
        if destino is not None and u == destino:
            return True
        for v in grafo.vizinhos(u):
            if v not in visitados:
                if visitar(v, u):
                    return True
        return False

    visitar(inicio, None)
    caminho = None
    if destino is not None and destino in visitados:
        caminho = _caminho(pai, destino, inicio)
    return ordem, caminho


def _caminho(pai, destino, inicio):
    lista = []
    atual = destino
    while atual is not None:
        lista.append(atual)
        atual = pai.get(atual)
    lista.reverse()
    if len(lista) == 0 or lista[0] != inicio:
        return None
    return lista