# Fase 3 — Mapa das Seções.

from ep.algorithms import bfs, dfs
from ep.algorithms import bfs_estados
from ep.game import consulta, mapa
from ep.solver import arvore_busca
from ep.solver.visitados import ControleVisitados


def caminho_posicoes(caminho_estados):
    if not caminho_estados:
        return []
    return [e.posicao for e in caminho_estados]


def jogar():
    print()
    print("--- Fase 3: Mapa das Seções ---")
    print("Objetivo: Centro F (porta do centro liberada em D).")
    print("Arquivo Oeste (E): porta liberada em H (pista de sequência).")

    grafo = mapa.criar_mapa()
    estado = mapa.estado_inicial()
    visitados_manual = ControleVisitados()
    visitados_manual.registrar(estado.chave())

    while True:
        print()
        print("Posição:", estado.posicao, "| Pistas:", estado.pistas)
        print("Portas:", estado.portas_liberadas, "| Energia:", estado.energia)
        print()
        print("1 - Listar conexões da posição atual")
        print("2 - Mover para um vizinho")
        print("3 - BFS no grafo (A→F, ignora portas)")
        print("4 - DFS no grafo (A→F, ignora portas)")
        print("5 - BFS com regras (a partir da posição atual)")
        print("6 - Consultar estado")
        print("7 - Reiniciar fase")
        print("0 - Sair da fase")
        op = input("Ação: ").strip()

        if op == "0":
            if mapa.vitoria_fase3(estado):
                print("Selo 3 concedido.")
            else:
                print("Rota ainda não válida para o Centro.")
            break
        if op == "1":
            viz = grafo.vizinhos(estado.posicao)
            print("Vizinhos:", viz)
            continue
        if op == "2":
            destino = input("Ir para (letra do mapa): ").strip().upper()
            novo, msg = mapa.mover(estado, destino, grafo)
            print(msg)
            if novo:
                estado = novo
                if not visitados_manual.registrar(estado.chave()):
                    print("Você já esteve neste estado (mesma posição, pistas e portas).")
                if mapa.vitoria_fase3(estado):
                    print("Centro alcançado com autenticação.")
            continue
        if op == "3":
            ordem, cam = bfs.buscar(grafo, "A", "F")
            print("Ordem BFS:", ordem)
            print("Caminho A→F (arestas apenas):", cam)
            continue
        if op == "4":
            ordem, cam = dfs.buscar(grafo, "A", "F")
            print("Ordem DFS:", ordem)
            print("Caminho A→F (arestas apenas):", cam)
            continue
        if op == "5":

            def expandir(e):
                return mapa.expandir_sucessores(e, grafo)

            ordem, caminho, resumo = bfs_estados.buscar(
                estado,
                expandir,
                mapa.vitoria_fase3,
            )
            print("Estados explorados:", len(ordem))
            if resumo and resumo.get("arestas_arvore"):
                arvore_busca.imprimir_arestas(resumo["arestas_arvore"], limite=12)
            if caminho:
                pos = caminho_posicoes(caminho)
                print("Caminho válido (vértices):", " → ".join(pos))
            else:
                print("Nenhum caminho válido encontrado com as regras.")
            continue
        if op == "6":
            consulta.consultar_mapa(estado)
            continue
        if op == "7":
            estado = mapa.estado_inicial()
            visitados_manual = ControleVisitados()
            visitados_manual.registrar(estado.chave())
            print("Fase reiniciada: volta ao ponto A.")
            continue
        print("Opção inválida.")