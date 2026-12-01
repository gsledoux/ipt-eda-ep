# Fase 5 — Sala de Consistência.

from ep.solver import arvore_busca
from ep.solver import busca


def _mostrar_resultado(r):
    print()
    print("Método:", r["metodo"].upper(), "| Cenário:", r["cenario"])
    print("Tempo (s): %.6f" % r["tempo_s"])
    print("Estados explorados:", r["estados_explorados"])
    print("Tamanho do caminho:", r["tamanho_caminho"])
    if r["max_fila_ou_pilha"] is not None:
        print("Máx. fila/pilha na busca:", r["max_fila_ou_pilha"])
    if r["custo_energia"] is not None:
        print("Energia gasta:", r["custo_energia"])
    if r["resumo_avl"]:
        print(
            "AVL: únicos=%d | barrados=%d | altura=%d"
            % (
                r["resumo_avl"]["estados_unicos"],
                r["resumo_avl"]["repetidos_barrados"],
                r["resumo_avl"]["altura_avl"],
            )
        )
    print("Validação:", r["mensagem"])
    if r["caminho"]:
        pos = [e.posicao for e in r["caminho"]]
        print("Trilha:", " → ".join(pos))
    if r.get("arestas_arvore"):
        arvore_busca.imprimir_arestas(r["arestas_arvore"], limite=12)


def comparar_bfs_dfs():
    print()
    print("--- Comparar BFS vs DFS (2 cenários do mapa) ---")
    blocos = busca.comparar_cenarios()
    for bloco in blocos:
        print()
        print(">>", bloco["nome"])
        print("BFS:")
        _mostrar_resultado_compacto(bloco["bfs"])
        print("DFS:")
        _mostrar_resultado_compacto(bloco["dfs"])
        tb = bloco["bfs"]["tamanho_caminho"]
        td = bloco["dfs"]["tamanho_caminho"]
        if tb and td:
            if tb <= td:
                print("BFS encontrou caminho com até", tb, "passos; DFS:", td)
            else:
                print("Atenção: revise validação (BFS deveria ser ótimo em passos).")


def _mostrar_resultado_compacto(r):
    print(
        "  passos=%d | explorados=%d | tempo=%.6fs | %s"
        % (r["tamanho_caminho"], r["estados_explorados"], r["tempo_s"], r["mensagem"])
    )


def auditoria():
    print()
    print("--- Auditoria de registros (seed + merge sort) ---")
    try:
        seed = int(input("Seed: ").strip())
    except ValueError:
        print("Seed inválida.")
        return
    rel = busca.auditoria_registros(seed)
    print("Registros:", rel["quantidade"])
    print("Comparações merge:", rel["comparacoes"])
    print("Movimentações merge:", rel["movimentacoes"])
    print("IDs preservados:", rel["ids_preservados"])
    print("Ordenação correta:", rel["ordenado"])
    if rel["aprovado"]:
        print("Auditoria aprovada — dados consistentes.")
    else:
        print("Auditoria reprovada.")


def jogar_auditoria_integrada():
    print()
    print("--- Auditoria integrada (fases 1 a 5 em sequência) ---")
    try:
        seed = int(input("Seed para o lote fictício: ").strip())
    except ValueError:
        print("Seed inválida.")
        return False
    rel = busca.auditoria_integrada(seed)
    busca.imprimir_auditoria_integrada(rel)
    return rel["consistente"]


def jogar():
    print()
    print("--- Fase 5: Sala de Consistência ---")
    print("Opção 6 faz o fluxo completo: lote, triagem, mapa e solver.")

    selo = False
    while True:
        print()
        print("1 - Resolver mapa com BFS")
        print("2 - Resolver mapa com DFS")
        print("3 - Comparar BFS vs DFS (2 cenários)")
        print("4 - Relatório de consistência (seed + ordenação)")
        print("5 - Reiniciar fase (volta a este menu)")
        print("6 - Auditoria integrada")
        print("7 - Consultar última busca no histórico")
        print("0 - Sair")
        op = input("Ação: ").strip()

        if op == "0":
            if selo:
                print("Selo 5 ok.")
            else:
                print("Rode a opção 6 antes de sair se quiser o selo.")
            break
        if op == "1":
            r = busca.resolver_mapa("bfs")
            _mostrar_resultado(r)
            continue
        if op == "2":
            r = busca.resolver_mapa("dfs")
            _mostrar_resultado(r)
            continue
        if op == "3":
            comparar_bfs_dfs()
            continue
        if op == "4":
            auditoria()
            continue
        if op == "5":
            print("Menu da fase reiniciado.")
            continue
        if op == "6":
            if jogar_auditoria_integrada():
                selo = True
            continue
        if op == "7":
            hist = busca.historico_metricas()
            if not hist:
                print("Nenhuma busca no histórico ainda.")
            else:
                _mostrar_resultado(hist[-1])
            continue
        print("Opção inválida.")


def resolver_rapido():
    print()
    print("=== Resolver (menu principal) ===")
    print("1 - BFS no espaço de estados")
    print("2 - DFS no espaço de estados")
    print("3 - Comparar BFS vs DFS")
    print("0 - Voltar")
    op = input("Escolha: ").strip()
    if op == "1":
        _mostrar_resultado(busca.resolver_mapa("bfs"))
    elif op == "2":
        _mostrar_resultado(busca.resolver_mapa("dfs"))
    elif op == "3":
        comparar_bfs_dfs()
    elif op != "0":
        print("Opção inválida.")