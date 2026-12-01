# Fase 2 — Central de Triagem.

from ep.game import fase2_regras
from ep.structures.fila import Fila
from ep.structures.lista_ligada import ListaLigada
from ep.structures.pilha import Pilha


def montar_fila_inicial():
    fila = Fila()
    for nome in ["E1", "E2", "E3", "E4", "E5", "E6"]:
        fila.enqueue(nome)
    return fila


def mostrar_estado(fila, pilha, custodia):
    print()
    print("Fila (entrada, FIFO):", fila.para_lista())
    print("Pilha (temporária, LIFO):", pilha.para_lista())
    print("Custódia (lista ligada):", custodia.percorrer())


def jogar():
    print()
    print("--- Fase 2: Central de Triagem ---")
    print("Objetivo: montar a custódia na ordem E2 → E4 → E1 → E6.")
    print("E3 e E5 não entram na custódia; tire da fila e deixe na pilha temporária.")

    fila = montar_fila_inicial()
    pilha = Pilha()
    custodia = ListaLigada()
    historico = []

    mostrar_estado(fila, pilha, custodia)

    while True:
        print()
        print("1 - Ver frente da fila")
        print("2 - Fila → pilha temporária")
        print("3 - Pilha → custódia")
        print("4 - Pilha → fim da fila (recolocar)")
        print("5 - Desfazer última ação válida")
        print("6 - Mostrar estruturas")
        print("7 - Consultar estado")
        print("8 - Reiniciar fase")
        print("0 - Voltar ao menu principal")
        op = input("Ação: ").strip()

        if op == "0":
            if fase2_regras.custodia_completa(custodia):
                print("Selo 2. Custódia certa.")
            else:
                print("Custódia ainda incompleta ou incorreta.")
            break
        if op == "1":
            frente = fila.frente()
            if frente is None:
                print("Fila vazia.")
            else:
                print("Próximo na fila:", frente)
            continue
        if op == "2":
            ok, msg = fase2_regras.mover_fila_para_pilha(fila, pilha)
            print(msg)
            if ok:
                historico.append({"tipo": "fila_pilha"})
                mostrar_estado(fila, pilha, custodia)
            continue
        if op == "3":
            ok, msg = fase2_regras.mover_pilha_para_custodia(pilha, custodia)
            print(msg)
            if ok:
                historico.append({"tipo": "pilha_custodia"})
                mostrar_estado(fila, pilha, custodia)
                if fase2_regras.custodia_completa(custodia):
                    print("Custódia montada. Você pode sair (0) para registrar o selo 2.")
            continue
        if op == "4":
            ok, msg = fase2_regras.mover_pilha_para_fila(pilha, fila)
            print(msg)
            if ok:
                historico.append({"tipo": "pilha_fila"})
                mostrar_estado(fila, pilha, custodia)
            continue
        if op == "5":
            if len(historico) == 0:
                print("Nenhuma ação válida para desfazer.")
            else:
                acao = historico.pop()
                ok, msg = fase2_regras.desfazer_ultima(acao, fila, pilha, custodia)
                print(msg)
                if ok:
                    mostrar_estado(fila, pilha, custodia)
            continue
        if op == "6":
            mostrar_estado(fila, pilha, custodia)
            continue
        if op == "7":
            mostrar_estado(fila, pilha, custodia)
            continue
        if op == "8":
            fila = montar_fila_inicial()
            pilha = Pilha()
            custodia = ListaLigada()
            historico = []
            print("Fase 2 reiniciada.")
            mostrar_estado(fila, pilha, custodia)
            continue
        print("Opção inválida.")