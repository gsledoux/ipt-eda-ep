# BFS com as mesmas regras do mapa.

from ep.solver.arvore_busca import rotulo
from ep.structures.fila import Fila
from ep.solver.visitados import ControleVisitados


def buscar(inicio, expandir, vitoria, usar_avl=True):
    fila = Fila()
    fila.enqueue(inicio)
    ordem = []
    arestas = []
    max_fila = 1
    pai = {inicio.chave(): (None, inicio)}
    visitados = None
    if usar_avl:
        visitados = ControleVisitados()
        visitados.registrar(inicio.chave())
    else:
        vistos = {inicio.chave(): True}

    while not fila.vazia():
        atual = fila.dequeue()
        ordem.append(atual)
        if vitoria(atual):
            caminho = _reconstruir(pai, atual)
            resumo = _montar_resumo(visitados, arestas, max_fila, usar_avl)
            return ordem, caminho, resumo
        for novo in expandir(atual):
            ch = novo.chave()
            if usar_avl:
                if visitados.registrar(ch):
                    pai[ch] = (atual.chave(), novo)
                    arestas.append((rotulo(atual), rotulo(novo)))
                    fila.enqueue(novo)
            else:
                if ch not in vistos:
                    vistos[ch] = True
                    pai[ch] = (atual.chave(), novo)
                    arestas.append((rotulo(atual), rotulo(novo)))
                    fila.enqueue(novo)
            if fila.tamanho() > max_fila:
                max_fila = fila.tamanho()

    resumo = _montar_resumo(visitados, arestas, max_fila, usar_avl)
    return ordem, None, resumo


def _montar_resumo(visitados, arestas, max_fila, usar_avl):
    if usar_avl:
        resumo = visitados.resumo()
    else:
        resumo = {}
    resumo["arestas_arvore"] = arestas
    resumo["max_fila"] = max_fila
    return resumo


def _reconstruir(pai, fim):
    caminho = []
    ch = fim.chave()
    while ch is not None:
        _, estado = pai[ch]
        caminho.append(estado)
        ch = pai[ch][0]
    caminho.reverse()
    return caminho