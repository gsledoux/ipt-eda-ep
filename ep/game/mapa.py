# Mapa Verídia — grafo e regras de movimento.

from ep.domain.estado import Estado
from ep.structures.grafo import Grafo

PISTA_AUTENTICACAO = "autenticacao"
PISTA_SEQUENCIA = "sequencia"
PORTA_OESTE = "porta_oeste"
PORTA_CENTRO = "porta_centro"

# Pistas coletadas ao visitar o vértice.
# Pista de sequência em H; depois libera a porta do arquivo Oeste (E).
PISTAS_NO_VERTICE = {
    "D": PISTA_AUTENTICACAO,
    "H": PISTA_SEQUENCIA,
}


def criar_mapa():
    g = Grafo()
    nomes = ["A", "B", "C", "D", "E", "F", "G", "H"]
    for n in nomes:
        g.add_vertice(n)
    arestas = [
        ("A", "B"),
        ("A", "C"),
        ("A", "G"),
        ("B", "D"),
        ("B", "H"),
        ("C", "D"),
        ("C", "E"),
        ("G", "D"),
        ("G", "H"),
        ("H", "C"),
        ("H", "E"),
        ("D", "F"),
        ("D", "E"),
        ("E", "F"),
    ]
    for a, b in arestas:
        g.add_aresta(a, b)
    return g


def estado_inicial():
    return Estado("A", [], [], 20)


def tem_porta(estado, nome):
    return nome in estado.portas_liberadas


def pode_mover_para(estado, destino, grafo):
    if destino not in grafo.vizinhos(estado.posicao):
        return False, "Não há conexão até " + destino + "."
    if destino == "E" and not tem_porta(estado, PORTA_OESTE):
        return False, "Arquivo Oeste bloqueado: porta oeste fechada (pista de sequência em H)."
    if destino == "F" and not tem_porta(estado, PORTA_CENTRO):
        return False, "Centro bloqueado: porta do centro fechada (autenticação em D)."
    if estado.energia <= 0:
        return False, "Sem energia para se mover."
    return True, "ok"


def mover(estado, destino, grafo):
    ok, msg = pode_mover_para(estado, destino, grafo)
    if not ok:
        return None, msg
    novo = estado.copia()
    novo.posicao = destino
    novo.energia = novo.energia - 1
    pista = PISTAS_NO_VERTICE.get(destino)
    if pista and pista not in novo.pistas:
        novo.pistas.append(pista)
    if destino == "H" and PISTA_SEQUENCIA in novo.pistas:
        if PORTA_OESTE not in novo.portas_liberadas:
            novo.portas_liberadas.append(PORTA_OESTE)
    if destino == "D" and PISTA_AUTENTICACAO in novo.pistas:
        if PORTA_CENTRO not in novo.portas_liberadas:
            novo.portas_liberadas.append(PORTA_CENTRO)
    return novo, "Chegou em " + destino + "."


def expandir_sucessores(estado, grafo):
    sucessores = []
    for viz in grafo.vizinhos(estado.posicao):
        novo, msg = mover(estado, viz, grafo)
        if novo is not None:
            sucessores.append(novo)
    return sucessores


def vitoria_fase3(estado):
    return (
        estado.posicao == "F"
        and estado.tem_pista(PISTA_AUTENTICACAO)
        and tem_porta(estado, PORTA_CENTRO)
    )