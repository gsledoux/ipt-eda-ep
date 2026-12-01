# Estados já vistos guardados na AVL.

from ep.structures.avl import ArvoreAVL


class ControleVisitados:
    def __init__(self):
        self.avl = ArvoreAVL()
        self.tentativas_repetidas = 0

    def registrar(self, chave):
        if self.avl.buscar(chave):
            self.tentativas_repetidas = self.tentativas_repetidas + 1
            return False
        self.avl.inserir(chave)
        return True

    def quantidade(self):
        return self._contar(self.avl.raiz)

    def _contar(self, no):
        if no is None:
            return 0
        return 1 + self._contar(no.esq) + self._contar(no.dir)

    def resumo(self):
        return {
            "estados_unicos": self.quantidade(),
            "repetidos_barrados": self.tentativas_repetidas,
            "altura_avl": self.avl.altura(),
            "rotacoes": len(self.avl.rotacoes),
        }