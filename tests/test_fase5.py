# Testes fase 5 — solver e auditoria.

from ep.domain.estado import Estado
from ep.game import mapa
from ep.solver import busca


def test_solver_bfs_acha_caminho_valido():
    r = busca.resolver_mapa("bfs", registrar=False)
    assert r["caminho"] is not None
    assert r["caminho_valido"] is True
    assert r["tamanho_caminho"] >= 4


def test_solver_dfs_acha_caminho_valido():
    r = busca.resolver_mapa("dfs", registrar=False)
    assert r["caminho"] is not None
    assert r["caminho_valido"] is True


def test_bfs_nao_pior_que_dfs_em_passos_cenario_padrao():
    bfs = busca.resolver_mapa("bfs", registrar=False)
    dfs = busca.resolver_mapa("dfs", registrar=False)
    assert bfs["tamanho_caminho"] <= dfs["tamanho_caminho"]


def test_rejeita_caminho_que_viola_regra():
    assert busca.caminho_rejeitado_por_regra() is True


def test_comparar_dois_cenarios():
    linhas = busca.comparar_cenarios()
    assert len(linhas) == 2
    for bloco in linhas:
        assert bloco["bfs"]["caminho_valido"]
        assert bloco["dfs"]["caminho_valido"]


def test_auditoria_seed_reproduzivel():
    a = busca.auditoria_registros(42)
    b = busca.auditoria_registros(42)
    assert a == b
    assert a["aprovado"] is True


def test_auditoria_seed_diferente():
    a = busca.auditoria_registros(1)
    b = busca.auditoria_registros(2)
    assert a["aprovado"] and b["aprovado"]
    assert a != b


def test_metricas_registradas_no_historico():
    busca.limpar_historico()
    busca.resolver_mapa("bfs")
    hist = busca.historico_metricas()
    assert len(hist) >= 1
    assert hist[-1]["estados_explorados"] > 0


def test_auditoria_integrada():
    rel = busca.auditoria_integrada(7)
    assert rel["consistente"]
    assert "arestas_arvore" in rel["bfs"]["resumo_avl"]


def test_cenario_baixa_energia_pode_falhar():
    inicio = Estado("A", [], [], 2)
    r = busca.resolver_mapa("bfs", inicio, registrar=False)
    assert r["caminho"] is None or r["caminho_valido"]