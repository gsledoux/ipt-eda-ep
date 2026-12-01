# Fase 4 — Cofre dos Estados (AVL indexa visitados).

from ep.algorithms import bfs_estados
from ep.domain.estado import Estado
from ep.game import mapa
from ep.structures.avl import ArvoreAVL


def demonstrar_chaves_distintas():
    print()
    print("Mesmo vértice, pistas diferentes → chaves de estado diferentes")
    e_sem = Estado("D", [], [], 10)
    e_com = Estado("D", [mapa.PISTA_AUTENTICACAO], [], 9)
    print("Chave sem pista:", e_sem.chave())
    print("Chave com autenticação:", e_com.chave())
    print("São iguais?", e_sem.chave() == e_com.chave())


def demonstrar_rotacao():
    print()
    print("Inserção 10, 20, 30 para forçar rotação na AVL:")
    avl = ArvoreAVL()
    for n in [10, 20, 30]:
        avl.inserir(n)
    print("Rotações:", avl.rotacoes)
    print("Altura:", avl.altura())


def jogar():
    print()
    print("--- Fase 4: Cofre dos Estados ---")
    demonstrar_chaves_distintas()
    demonstrar_rotacao()

    grafo = mapa.criar_mapa()

    def expandir(e):
        return mapa.expandir_sucessores(e, grafo)

    print()
    print("BFS no mapa usando AVL para não repetir estado...")
    ordem, caminho, resumo = bfs_estados.buscar(
        mapa.estado_inicial(),
        expandir,
        mapa.vitoria_fase3,
        usar_avl=True,
    )

    if resumo:
        print("Estados únicos na AVL:", resumo["estados_unicos"])
        print("Tentativas repetidas barradas:", resumo["repetidos_barrados"])
        print("Altura da AVL:", resumo["altura_avl"])
        print("Rotações durante inserções:", resumo["rotacoes"])

    if caminho:
        pos = [e.posicao for e in caminho]
        print("Caminho válido:", " → ".join(pos))
        print("Selo 4 ok.")
    else:
        print("Não achou solução.")