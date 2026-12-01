# Pilha, fila e fase 2.

from ep.game import fase2_regras
from ep.structures.fila import Fila
from ep.structures.lista_ligada import ListaLigada
from ep.structures.pilha import Pilha


def test_pilha_vazia():
    p = Pilha()
    assert p.pop() is None
    assert p.ver_topo() is None


def test_pilha_lifo():
    p = Pilha()
    p.push("A")
    p.push("B")
    assert p.pop() == "B"
    assert p.pop() == "A"


def test_fila_fifo():
    f = Fila()
    f.enqueue("E1")
    f.enqueue("E2")
    assert f.dequeue() == "E1"
    assert f.frente() == "E2"


def test_fila_vazia_dequeue():
    f = Fila()
    assert f.dequeue() is None


def test_lista_inserir_percorrer():
    lista = ListaLigada()
    lista.inserir_fim("E2")
    lista.inserir_fim("E4")
    assert lista.percorrer() == ["E2", "E4"]


def test_lista_remover_fim():
    lista = ListaLigada()
    lista.inserir_fim("E1")
    lista.inserir_fim("E2")
    assert lista.remover_fim() == "E2"
    assert lista.percorrer() == ["E1"]


def test_rejeita_e3_na_custodia():
    custodia = ListaLigada()
    ok, msg = fase2_regras.pode_inserir_custodia(custodia, "E3")
    assert ok is False


def test_custodia_sequencia_correta():
    custodia = ListaLigada()
    pilha = Pilha()
    fila = Fila()
    for ev in ["E1", "E2", "E3", "E4", "E5", "E6"]:
        fila.enqueue(ev)

    fase2_regras.mover_fila_para_pilha(fila, pilha)
    fase2_regras.mover_fila_para_pilha(fila, pilha)
    fase2_regras.mover_pilha_para_custodia(pilha, custodia)
    fase2_regras.mover_fila_para_pilha(fila, pilha)
    fase2_regras.mover_fila_para_pilha(fila, pilha)
    fase2_regras.mover_pilha_para_custodia(pilha, custodia)
    fase2_regras.mover_fila_para_pilha(fila, pilha)
    fase2_regras.mover_fila_para_pilha(fila, pilha)
    fase2_regras.mover_pilha_para_fila(pilha, fila)
    fase2_regras.mover_pilha_para_fila(pilha, fila)
    fase2_regras.mover_pilha_para_fila(pilha, fila)
    fase2_regras.mover_pilha_para_custodia(pilha, custodia)
    fase2_regras.mover_fila_para_pilha(fila, pilha)
    fase2_regras.mover_pilha_para_custodia(pilha, custodia)

    assert fase2_regras.custodia_completa(custodia)


def test_desfazer_fila_pilha():
    fila = Fila()
    fila.enqueue("E1")
    pilha = Pilha()
    fase2_regras.mover_fila_para_pilha(fila, pilha)
    ok, _ = fase2_regras.desfazer_ultima({"tipo": "fila_pilha"}, fila, pilha, ListaLigada())
    assert ok
    assert fila.frente() == "E1"
    assert pilha.vazia()