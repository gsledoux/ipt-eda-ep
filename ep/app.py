# Menu principal do jogo.


def instrucoes():
    return (
        "Urna Lógica — Verídia (fictícia)\n"
        "Missão: cinco selos — ordenação, triagem, mapa, AVL, consistência final.\n"
        "Manual (opção 1): cada jogada inválida mostra o motivo.\n"
        "Solver (opção 2): mesmas regras do mapa; BFS ou DFS nos estados.\n"
        "Métricas (opção 4): últimas buscas (tempo, estados, caminho, energia).\n"
    )


def menu():
    print()
    print("=== Urna Lógica — Verídia ===")
    print("1 - Jogar")
    print("2 - Resolver (solver)")
    print("3 - Instruções")
    print("4 - Resultados / métricas")
    print("0 - Sair")
    print()


def rodar():
    while True:
        menu()
        opcao = input("Escolha: ").strip()

        if opcao == "0":
            print("Até logo.")
            break
        if opcao == "1":
            from ep.game import fase1, fase2, fase3, fase4, fase5

            print()
            print("1 - Fase 1 (arquivo embaralhado)")
            print("2 - Fase 2 (central de triagem)")
            print("3 - Fase 3 (mapa / grafo)")
            print("4 - Fase 4 (AVL / estados visitados)")
            print("5 - Fase 5 (consistência / solver)")
            print("0 - Voltar ao menu principal")
            sub = input("Fase: ").strip()
            if sub == "1":
                fase1.jogar()
            elif sub == "2":
                fase2.jogar()
            elif sub == "3":
                fase3.jogar()
            elif sub == "4":
                fase4.jogar()
            elif sub == "5":
                fase5.jogar()
            elif sub != "0":
                print("Fase inválida.")
        elif opcao == "2":
            from ep.game import fase5

            fase5.resolver_rapido()
        elif opcao == "3":
            print()
            print(instrucoes())
        elif opcao == "4":
            from ep.solver import busca

            hist = busca.historico_metricas()
            if not hist:
                print("Nenhuma busca registrada ainda. Use opção 2 ou Fase 5.")
            else:
                print()
                print("Últimas execuções do solver (máx. 20):")
                for r in hist[-10:]:
                    print(
                        "- %s | %s | %.6fs | explorados=%d | passos=%d | %s"
                        % (
                            r["metodo"].upper(),
                            r["cenario"],
                            r["tempo_s"],
                            r["estados_explorados"],
                            r["tamanho_caminho"],
                            r["mensagem"],
                        )
                    )
        else:
            print("Opção inválida. Use 0–4.")


if __name__ == "__main__":
    # Rodando ep/app.py direto no VS Code: ajusta o path para achar o pacote.
    if __package__ is None:
        import os
        import sys

        raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        sys.path.insert(0, raiz)
    rodar()