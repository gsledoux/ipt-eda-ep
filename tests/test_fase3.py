# Testes fase 3 — grafo, BFS/DFS, regras do mapa.

from ep.algorithms import bfs, dfs
from ep.algorithms import bfs_estados
from ep.domain.estado import Estado
from ep.game import mapa
from ep.structures.grafo import Grafo


def test_grafo_oito_vertices_dez_arestas():
    g = mapa.criar_mapa()
    assert len(g.vertices()) >= 8
    total = 0
    for v in g.vertices():
        total = total + len(g.vizinhos(v))
    assert total >= 20  # cada aresta conta 2 vezes


def test_bfs_menor_caminho_simples():
    g = Grafo()
    for letra in ["A", "B", "C", "D"]:
        g.add_vertice(letra)
    g.add_aresta("A", "B")
    g.add_aresta("B", "C")
    g.add_aresta("A", "D")
    g.add_aresta("D", "C")
    ordem, caminho = bfs.buscar(g, "A", "C")
    assert caminho == ["A", "B", "C"] or caminho == ["A", "D", "C"]
    assert len(caminho) == 3


def test_dfs_encontra_destino():
    g = mapa.criar_mapa()
    ordem, caminho = dfs.buscar(g, "A", "F")
    assert "F" in ordem
    assert caminho is not None
    assert caminho[0] == "A"
    assert caminho[-1] == "F"


def test_bloqueia_oeste_sem_sequencia():
    estado = Estado("C", [], [], 10)
    g = mapa.criar_mapa()
    ok, msg = mapa.pode_mover_para(estado, "E", g)
    assert ok is False
    assert "Oeste" in msg or "porta" in msg


def test_bloqueia_centro_sem_autenticacao():
    estado = Estado("D", [], [], 10)
    g = mapa.criar_mapa()
    ok, _ = mapa.pode_mover_para(estado, "F", g)
    assert ok is False


def test_estados_diferentes_mesmo_vertice():
    e1 = Estado("D", [], [], 10)
    e2 = Estado("D", [mapa.PISTA_AUTENTICACAO], [], 9)
    assert e1.chave() != e2.chave()


def test_bfs_com_regras_aceita_so_caminho_valido():
    g = mapa.criar_mapa()

    def expandir(e):
        return mapa.expandir_sucessores(e, g)

    _, caminho, _ = bfs_estados.buscar(
        mapa.estado_inicial(),
        expandir,
        mapa.vitoria_fase3,
    )
    assert caminho is not None
    for estado in caminho:
        if estado.posicao == "E":
            assert estado.tem_pista(mapa.PISTA_SEQUENCIA)
    ultimo = caminho[-1]
    assert ultimo.posicao == "F"
    assert ultimo.tem_pista(mapa.PISTA_AUTENTICACAO)


def test_cenario_regra_oeste_bloqueada():
    # C→E sem porta liberada deve falhar.
    estado = Estado("C", [], [], 10)
    g = mapa.criar_mapa()
    novo, _ = mapa.mover(estado, "E", g)
    assert novo is None


def test_bfs_grafo_nao_igual_bfs_estados():
    g = mapa.criar_mapa()
    _, caminho_grafo = bfs.buscar(g, "A", "F")

    def expandir(e):
        return mapa.expandir_sucessores(e, g)

    ordem_estados, caminho_estados, _ = bfs_estados.buscar(
        mapa.estado_inicial(), expandir, mapa.vitoria_fase3
    )
    assert caminho_grafo is not None
    assert caminho_estados is not None
    assert len(ordem_estados) > len(caminho_grafo)