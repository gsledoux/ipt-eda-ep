# Testes da fase 1 — ordenação e lote.

from ep.algorithms import bubble, merge, quick
from ep.data.registros import embaralhar, gerar_lote
from ep.domain.registro import Registro
from ep.game import fase1
from ep.structures import vetor


def ordenar_com_todos(lista):
    return bubble.ordenar(lista)[0]


def test_lista_vazia():
    resultado, cmp, mov = bubble.ordenar([])
    assert resultado == []
    assert cmp == 0
    assert mov == 0


def test_um_elemento():
    r = Registro("VR-0001", 1, 1, 10, "10:00:00", "PENDENTE")
    for ordem in (bubble.ordenar, merge.ordenar, quick.ordenar):
        saida, _, _ = ordem([r])
        assert len(saida) == 1


def test_mesmos_ids_apos_ordenar():
    base = gerar_lote(42, 12)
    emb = embaralhar(base, 42)
    for ordem in (bubble.ordenar, merge.ordenar, quick.ordenar):
        ordenados, _, _ = ordem(emb)
        assert vetor.mesmos_ids(emb, ordenados)


def test_ja_ordenado():
    a = Registro("VR-A", 1, 1, 1, "08:00:00", "PENDENTE")
    b = Registro("VR-B", 1, 2, 1, "09:00:00", "PENDENTE")
    lista = [a, b]
    ordenados, _, _ = merge.ordenar(lista)
    ok, _ = vetor.esta_ordenado_auditoria(ordenados)
    assert ok


def test_ordem_inversa():
    a = Registro("VR-A", 3, 1, 1, "10:00:00", "PENDENTE")
    b = Registro("VR-B", 1, 1, 1, "10:00:00", "PENDENTE")
    lista = [a, b]
    ordenados, _, _ = quick.ordenar(lista)
    ok, _ = vetor.esta_ordenado_auditoria(ordenados)
    assert ok
    assert ordenados[0].zona == 1


def test_mesmo_horario_zonas_diferentes():
    # Mesmo horário: ordena por zona.
    a = Registro("VR-1", 2, 5, 1, "12:00:00", "PENDENTE")
    b = Registro("VR-2", 1, 99, 1, "12:00:00", "PENDENTE")
    lista = [a, b]
    ordenados = ordenar_com_todos(lista)
    assert ordenados[0].zona == 1
    assert ordenados[1].zona == 2


def test_seed_reproduz_embaralhamento():
    l1 = embaralhar(gerar_lote(7), 99)
    l2 = embaralhar(gerar_lote(7), 99)
    ids1 = [r.id_registro for r in l1]
    ids2 = [r.id_registro for r in l2]
    assert ids1 == ids2


def test_validar_lote_ok():
    base = gerar_lote(1, 5)
    emb = embaralhar(base, 1)
    ordenados, _, _ = merge.ordenar(emb)
    ok, msg = fase1.validar_lote(emb, ordenados)
    assert ok
    assert "Selo" in msg