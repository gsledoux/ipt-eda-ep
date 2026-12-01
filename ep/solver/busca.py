# Busca automática no mapa.

import time

from ep.algorithms import bfs_estados, dfs_estados
from ep.algorithms import merge
from ep.data.registros import embaralhar, gerar_lote
from ep.game import mapa
from ep.solver import arvore_busca
from ep.structures import vetor

# Últimas execuções para o menu de métricas.
_historico = []


def _buscar(metodo, inicio, expandir, vitoria):
    if metodo == "dfs":
        return dfs_estados.buscar(inicio, expandir, vitoria, usar_avl=True)
    return bfs_estados.buscar(inicio, expandir, vitoria, usar_avl=True)


def resolver_mapa(metodo="bfs", estado_inicial=None, registrar=True):
    if metodo not in ("bfs", "dfs"):
        metodo = "bfs"
    grafo = mapa.criar_mapa()
    if estado_inicial is None:
        estado_inicial = mapa.estado_inicial()

    def expandir(e):
        return mapa.expandir_sucessores(e, grafo)

    t0 = time.perf_counter()
    ordem, caminho, resumo_avl = _buscar(
        metodo, estado_inicial, expandir, mapa.vitoria_fase3
    )
    tempo = time.perf_counter() - t0

    ok_caminho, msg_caminho = validar_trilha(caminho, grafo)
    custo = _custo_energia(caminho, estado_inicial)

    max_estrutura = None
    if resumo_avl:
        max_estrutura = resumo_avl.get("max_fila")
        if max_estrutura is None:
            max_estrutura = resumo_avl.get("max_pilha")

    resultado = {
        "metodo": metodo,
        "cenario": _nome_cenario(estado_inicial),
        "tempo_s": tempo,
        "estados_explorados": len(ordem),
        "tamanho_caminho": len(caminho) if caminho else 0,
        "custo_energia": custo,
        "caminho_valido": ok_caminho,
        "mensagem": msg_caminho,
        "caminho": caminho,
        "resumo_avl": resumo_avl,
        "max_fila_ou_pilha": max_estrutura,
        "arestas_arvore": resumo_avl.get("arestas_arvore") if resumo_avl else [],
    }
    if registrar:
        _historico.append(resultado)
        if len(_historico) > 20:
            del _historico[0]
    return resultado


def _nome_cenario(estado):
    return estado.posicao + "|e=" + str(estado.energia)


def _custo_energia(caminho, inicio):
    if not caminho:
        return None
    return inicio.energia - caminho[-1].energia


def validar_trilha(caminho, grafo):
    if caminho is None or len(caminho) == 0:
        return False, "Caminho vazio."
    for i in range(len(caminho) - 1):
        atual = caminho[i]
        proximo = caminho[i + 1]
        if proximo.posicao not in grafo.vizinhos(atual.posicao):
            return False, "Salto inválido: " + atual.posicao + "→" + proximo.posicao
        esperado, msg = mapa.mover(atual, proximo.posicao, grafo)
        if esperado is None:
            return False, msg
        if esperado.chave() != proximo.chave():
            return False, "Estado inconsistente após mover para " + proximo.posicao
    ultimo = caminho[-1]
    if not mapa.vitoria_fase3(ultimo):
        return False, "Chegada sem vitória válida (falta autenticação ou posição errada)."
    return True, "Trilha respeita portas, pistas e energia."


def caminho_rejeitado_por_regra():
    # Caminho inventado C→E sem porta não pode ser válido.
    grafo = mapa.criar_mapa()
    from ep.domain.estado import Estado

    estado = Estado("C", [], [], 10)
    novo, _ = mapa.mover(estado, "E", grafo)
    if novo is not None:
        return False
    falso = [estado, Estado("E", [], [], 9)]
    ok, _ = validar_trilha(falso, grafo)
    return ok is False


def comparar_cenarios():
    from ep.domain.estado import Estado

    cenarios = [
        ("mapa padrão (A, energia 20)", mapa.estado_inicial()),
        ("partida em B, energia 12", Estado("B", [], [], 12)),
    ]
    linhas = []
    for nome, inicio in cenarios:
        bfs = resolver_mapa("bfs", inicio, registrar=False)
        dfs = resolver_mapa("dfs", inicio, registrar=False)
        linhas.append(
            {
                "nome": nome,
                "bfs": bfs,
                "dfs": dfs,
            }
        )
        _historico.append(bfs)
        _historico.append(dfs)
    return linhas


def auditoria_registros(seed):
    # Seed fixa + merge sort + conferência de IDs.
    originais = gerar_lote(seed)
    embaralhados = embaralhar(originais, seed)
    ordenados, comparacoes, movimentacoes = merge.ordenar(embaralhados)
    ok_ids = vetor.mesmos_ids(embaralhados, ordenados)
    ok_ordem, _ = vetor.esta_ordenado_auditoria(ordenados)
    return {
        "seed": seed,
        "quantidade": len(ordenados),
        "comparacoes": comparacoes,
        "movimentacoes": movimentacoes,
        "ids_preservados": ok_ids,
        "ordenado": ok_ordem,
        "aprovado": ok_ids and ok_ordem,
    }


def historico_metricas():
    return _historico[:]


def limpar_historico():
    _historico.clear()


def auditoria_integrada(seed):
    # Resumo do fluxo das fases + busca no mapa.
    rel_lote = auditoria_registros(seed)
    texto = []
    texto.append("Etapa 1 — Arquivo: " + ("aprovado" if rel_lote["aprovado"] else "reprovado"))
    texto.append("Etapa 2 — Triagem: regras da custódia E2, E4, E1, E6.")
    texto.append("Etapa 3/4 — Mapa + estados na AVL...")
    bfs = resolver_mapa("bfs", registrar=False)
    dfs = resolver_mapa("dfs", registrar=False)
    texto.append(
        "Etapa 5 — Consistência: "
        + ("trilha válida." if bfs["caminho_valido"] else "sem solução.")
    )
    return {
        "seed": seed,
        "lote": rel_lote,
        "bfs": bfs,
        "dfs": dfs,
        "relatorio": texto,
        "consistente": rel_lote["aprovado"] and bfs["caminho_valido"],
    }


def imprimir_auditoria_integrada(rel):
    print()
    print("=== Auditoria integrada ===")
    for linha in rel["relatorio"]:
        print(" ", linha)
    print()
    print("Ordenação merge: comparacoes=%d movimentacoes=%d" % (
        rel["lote"]["comparacoes"],
        rel["lote"]["movimentacoes"],
    ))
    print("BFS: passos=%d estados=%d max_fila=%s" % (
        rel["bfs"]["tamanho_caminho"],
        rel["bfs"]["estados_explorados"],
        rel["bfs"]["max_fila_ou_pilha"],
    ))
    print("DFS: passos=%d estados=%d max_pilha=%s" % (
        rel["dfs"]["tamanho_caminho"],
        rel["dfs"]["estados_explorados"],
        rel["dfs"]["max_fila_ou_pilha"],
    ))
    if rel["bfs"]["arestas_arvore"]:
        arvore_busca.imprimir_arestas(rel["bfs"]["arestas_arvore"], limite=12)
    if rel["consistente"]:
        print()
        print("Fechamento: tudo bate com as regras do jogo.")
    else:
        print()
        print("Fechamento: algo falhou (lote ou mapa).")