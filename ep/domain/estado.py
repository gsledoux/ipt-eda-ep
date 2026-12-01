# Estado do mapa: posição, pistas, portas liberadas, energia.


class Estado:
    def __init__(self, posicao, pistas, portas_liberadas, energia):
        self.posicao = posicao
        self.pistas = list(pistas)
        self.portas_liberadas = list(portas_liberadas)
        self.energia = energia

    def copia(self):
        return Estado(
            self.posicao,
            self.pistas[:],
            self.portas_liberadas[:],
            self.energia,
        )

    def chave(self):
        # Mesmo vértice com pistas ou portas diferentes = outro estado.
        pistas = tuple(sorted(self.pistas))
        portas = tuple(sorted(self.portas_liberadas))
        return (self.posicao, pistas, portas, self.energia)

    def tem_pista(self, nome):
        return nome in self.pistas