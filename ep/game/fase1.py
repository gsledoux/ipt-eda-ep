# Fase 1 — O Arquivo Embaralhado.

from ep.algorithms import bubble, merge, quick
from ep.data.registros import embaralhar, gerar_lote
from ep.structures import vetor


def listar_registros(lista):
    for r in lista:
        print(
            "  %s | zona %02d sec %03d | %s | %s | %s"
            % (r.id_registro, r.zona, r.secao, r.opcao, r.timestamp, r.status)
        )


def escolher_ordenacao():
    print("1 - Bubble sort")
    print("2 - Merge sort")
    print("3 - Quick sort")
    op = input("Algoritmo: ").strip()
    if op == "1":
        return bubble.ordenar
    if op == "2":
        return merge.ordenar
    if op == "3":
        return quick.ordenar
    return None


def validar_lote(antes, depois):
    if not vetor.mesmos_ids(antes, depois):
        return False, "Algum registro sumiu ou foi duplicado."
    ok, pos = vetor.esta_ordenado_auditoria(depois)
    if not ok:
        return False, "Ordem incorreta a partir da posição %d." % pos
    return True, "Lote ok. Selo 1."


def jogar():
    print()
    print("--- Fase 1: O Arquivo Embaralhado ---")
    try:
        seed_texto = input("Seed (número inteiro): ").strip()
        seed = int(seed_texto)
    except ValueError:
        print("Seed inválida.")
        return False

    originais = gerar_lote(seed)
    registros = embaralhar(originais, seed)
    ordenados = None

    while True:
        print("\nRegistros embaralhados:")
        listar_registros(registros)
        print()
        print("1 - Ordenar (escolher algoritmo)")
        print("2 - Consultar critério / lote")
        print("3 - Reiniciar embaralhamento (mesma seed)")
        print("0 - Sair da fase")
        op = input("Ação: ").strip()

        if op == "0":
            if ordenados is not None:
                ok, mensagem = validar_lote(registros, ordenados)
                print(mensagem)
                return ok
            print("Nenhuma ordenação feita ainda.")
            return False
        if op == "1":
            ordenar = escolher_ordenacao()
            if ordenar is None:
                print("Algoritmo inválido.")
                continue
            ordenados, comparacoes, movimentacoes = ordenar(registros)
            print("\nDepois da ordenação (critério auditoria: zona, seção, horário):")
            listar_registros(ordenados)
            print("Comparações: %d | Movimentações: %d" % (comparacoes, movimentacoes))
            continue
        if op == "2":
            from ep.game import consulta

            consulta.consultar_registros(registros)
            continue
        if op == "3":
            registros = embaralhar(originais, seed)
            ordenados = None
            print("Lote embaralhado de novo (seed %d)." % seed)
            continue
        print("Opção inválida.")