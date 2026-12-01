# DFS nos estados — pilha nossa, mesmas regras do mapa.

from ep.solver.arvore_busca import rotulo
from ep.structures.pilha import Pilha
from ep.solver.visitados import ControleVisitados


def buscar(inicio, expandir, vitoria, usar_avl=True):
    pilha = Pilha()
    pilha.push(inicio)
    ordem = []
    arestas = []
    max_pilha = 1
    pai = {inicio.chave(): (None, inicio)}
    visitados = None
    if usar_avl:
        visitados = ControleVisitados()
        visitados.registrar(inicio.chave())
    else:
        vistos = {inicio.chave(): True}

    while not pilha.vazia():
        atual = pilha.pop()
        ordem.append(atual)
        if vitoria(atual):
            caminho = _reconstruir(pai, atual)
            resumo = _montar_resumo(visitados, arestas, max_pilha, usar_avl)
            return ordem, caminho, resumo
        for novo in expandir(atual):
            ch = novo.chave()
            if usar_avl:
                if visitados.registrar(ch):
                    pai[ch] = (atual.chave(), novo)
                    arestas.append((rotulo(atual), rotulo(novo)))
                    pilha.push(novo)
            else:
                if ch not in vistos:
                    vistos[ch] = True
                    pai[ch] = (atual.chave(), novo)
                    arestas.append((rotulo(atual), rotulo(novo)))
                    pilha.push(novo)
            if pilha.tamanho() > max_pilha:
                max_pilha = pilha.tamanho()

    resumo = _montar_resumo(visitados, arestas, max_pilha, usar_avl)
    return ordem, None, resumo


def _montar_resumo(visitados, arestas, max_pilha, usar_avl):
    if usar_avl:
        resumo = visitados.resumo()
    else:
        resumo = {}
    resumo["arestas_arvore"] = arestas
    resumo["max_pilha"] = max_pilha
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