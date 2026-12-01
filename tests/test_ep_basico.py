# Testes básicos de integração.

from ep.algorithms import bubble, merge, quick
from ep.data.registros import gerar_lote
from ep.domain.registro import Registro
from ep.game import mapa
from ep.solver import busca
from ep.structures.fila import Fila
from ep.structures.grafo import Grafo
from ep.structures.lista_ligada import ListaLigada
from ep.structures.pilha import Pilha


def test_lista_buscar():
    lista = ListaLigada()
    lista.inserir_fim("E2")
    assert lista.buscar("E2")
    assert not lista.buscar("E99")


def test_ordenacao_tres_iguais():
    base = gerar_lote(11, 6)
    emb = base[:]
    emb.reverse()
    b = bubble.ordenar(emb)[0]
    m = merge.ordenar(emb)[0]
    q = quick.ordenar(emb)[0]
    ids_b = [r.id_registro for r in b]
    ids_m = [r.id_registro for r in m]
    ids_q = [r.id_registro for r in q]
    assert ids_b == ids_m == ids_q


def test_ordenacao_com_repetidos_na_chave():
    a = Registro("VR-1", 1, 1, 1, "10:00:00", "PENDENTE")
    b = Registro("VR-2", 1, 1, 2, "10:00:00", "PENDENTE")
    c = Registro("VR-3", 2, 1, 1, "10:00:00", "PENDENTE")
    lista = [c, b, a]
    ordenados, _, _ = merge.ordenar(lista)
    assert ordenados[0].zona == 1
    assert ordenados[2].zona == 2


def test_grafo_sem_caminho():
    g = Grafo()
    g.add_vertice("X")
    g.add_vertice("Y")
    from ep.algorithms import bfs

    ordem, caminho = bfs.buscar(g, "X", "Y")
    assert caminho is None


def test_porta_oeste_precisa_liberar():
    from ep.domain.estado import Estado

    # Tem pista na lista mas porta ainda fechada (não passou por H).
    estado = Estado("C", [mapa.PISTA_SEQUENCIA], [], 10)
    g = mapa.criar_mapa()
    ok, _ = mapa.pode_mover_para(estado, "E", g)
    assert ok is False


def test_porta_centro_apos_d():
    g = mapa.criar_mapa()
    e = mapa.estado_inicial()
    e, _ = mapa.mover(e, "B", g)
    e, _ = mapa.mover(e, "D", g)
    assert mapa.PORTA_CENTRO in e.portas_liberadas


def test_integracao_solver_respeita_regras():
    r = busca.resolver_mapa("bfs", registrar=False)
    assert r["caminho_valido"] is True


def test_auditoria_integrada():
    rel = busca.auditoria_integrada(99)
    assert rel["consistente"] is True
    assert len(rel["relatorio"]) >= 4


def test_fila_tamanho_maximo_pequeno():
    f = Fila()
    f.enqueue(1)
    f.enqueue(2)
    assert f.tamanho() == 2


def test_pilha_pop_vazia():
    p = Pilha()
    assert p.pop() is None