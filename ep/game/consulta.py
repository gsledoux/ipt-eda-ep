# Textos para consultar estado do jogador.


def consultar_mapa(estado):
    print()
    print("--- Estado atual (mapa) ---")
    print("Posição:", estado.posicao)
    print("Pistas coletadas:", estado.pistas)
    print("Portas liberadas:", estado.portas_liberadas)
    print("Energia restante:", estado.energia)


def consultar_registros(lista):
    print()
    print("--- Lote atual ---")
    print("Quantidade de registros:", len(lista))
    if len(lista) == 0:
        return
    print("Primeiro:", lista[0].id_registro, "| Último:", lista[-1].id_registro)
    print("Critério da auditoria: zona → seção → horário.")