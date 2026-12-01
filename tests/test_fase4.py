# AVL e visitados.

from ep.domain.estado import Estado
from ep.game import mapa
from ep.solver.visitados import ControleVisitados
from ep.structures.avl import ArvoreAVL


def test_avl_busca_inexistente():
    avl = ArvoreAVL()
    avl.inserir(5)
    assert avl.buscar(5)
    assert not avl.buscar(99)


def test_avl_rotacao_direita():
    avl = ArvoreAVL()
    avl.inserir(30)
    avl.inserir(20)
    avl.inserir(10)
    assert "RD" in avl.rotacoes
    assert avl.altura() <= 1


def test_visitados_nao_repete_chave():
    ctrl = ControleVisitados()
    ch = ("A", (), (), 20)
    assert ctrl.registrar(ch)
    assert not ctrl.registrar(ch)
    assert ctrl.tentativas_repetidas == 1


def test_mesmo_vertice_chaves_diferentes():
    e1 = Estado("D", [], [], 10)
    e2 = Estado("D", ["autenticacao"], [], 9)
    assert e1.chave() != e2.chave()
    ctrl = ControleVisitados()
    assert ctrl.registrar(e1.chave())
    assert ctrl.registrar(e2.chave())


def test_inserir_estados_mapa_na_avl():
    from ep.algorithms import bfs_estados

    g = mapa.criar_mapa()

    def expandir(e):
        return mapa.expandir_sucessores(e, g)

    _, _, resumo = bfs_estados.buscar(
        mapa.estado_inicial(), expandir, mapa.vitoria_fase3, usar_avl=True
    )
    assert resumo["estados_unicos"] > 0
    assert resumo["repetidos_barrados"] >= 0