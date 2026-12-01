# Mostra arestas da busca (de estado em estado).


def rotulo(estado):
    # Texto curto para o relatório (posição, pistas, portas, energia).
    p = ",".join(estado.pistas) if estado.pistas else "-"
    pt = ",".join(estado.portas_liberadas) if estado.portas_liberadas else "-"
    return estado.posicao + " [p:" + p + " | pt:" + pt + " | e:" + str(estado.energia) + "]"


def imprimir_arestas(arestas, limite=25):
    if not arestas:
        print("Nenhuma aresta registrada.")
        return
    print("Exploração (estado pai -> estado filho), primeiras arestas:")
    for i in range(min(limite, len(arestas))):
        pai, filho = arestas[i]
        print(" ", pai, "→", filho)
    if len(arestas) > limite:
        print("... e mais", len(arestas) - limite, "arestas.")