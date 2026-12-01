# Regras da Fase 2 — cada função devolve (ok, mensagem).

SEQUENCIA_CUSTODIA = ["E2", "E4", "E1", "E6"]


def proxima_na_custodia(lista):
    atual = lista.percorrer()
    if len(atual) >= len(SEQUENCIA_CUSTODIA):
        return None
    return SEQUENCIA_CUSTODIA[len(atual)]


def pode_inserir_custodia(lista, evidencia):
    esperado = proxima_na_custodia(lista)
    if esperado is None:
        return False, "A lista de custódia já está completa."
    if evidencia not in SEQUENCIA_CUSTODIA:
        return False, evidencia + " não faz parte da custódia (só E2, E4, E1, E6)."
    if evidencia != esperado:
        return False, "Era esperado " + esperado + ", não " + evidencia + "."
    return True, "ok"


def custodia_completa(lista):
    return lista.percorrer() == SEQUENCIA_CUSTODIA


def mover_fila_para_pilha(fila, pilha):
    if fila.vazia():
        return False, "Fila de entrada vazia."
    item = fila.dequeue()
    pilha.push(item)
    return True, item + " saiu da fila e foi para a pilha temporária."


def mover_pilha_para_fila(pilha, fila):
    if pilha.vazia():
        return False, "Pilha temporária vazia."
    item = pilha.pop()
    fila.enqueue(item)
    return True, item + " foi para o fim da fila de entrada."


def mover_pilha_para_custodia(pilha, custodia):
    if pilha.vazia():
        return False, "Pilha temporária vazia."
    item = pilha.ver_topo()
    ok, msg = pode_inserir_custodia(custodia, item)
    if not ok:
        return False, msg
    pilha.pop()
    custodia.inserir_fim(item)
    return True, item + " entrou na custódia."


def desfazer_ultima(acao, fila, pilha, custodia):
    if acao is None:
        return False, "Nada para desfazer."
    tipo = acao["tipo"]
    if tipo == "fila_pilha":
        item = pilha.pop()
        if item is None:
            return False, "Erro ao desfazer."
        fila.inserir_no_inicio(item)
        return True, "Desfez: " + item + " voltou para a frente da fila."
    if tipo == "pilha_custodia":
        item = custodia.remover_fim()
        if item is None:
            return False, "Erro ao desfazer."
        pilha.push(item)
        return True, "Desfez: " + item + " saiu da custódia e voltou para a pilha."
    if tipo == "pilha_fila":
        item = fila.remover_ultimo()
        if item is None:
            return False, "Erro ao desfazer."
        pilha.push(item)
        return True, "Desfez: " + item + " saiu do fim da fila e voltou para a pilha."
    return False, "Ação desconhecida."