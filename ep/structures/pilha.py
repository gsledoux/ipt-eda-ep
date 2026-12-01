# Pilha (último entra, primeiro sai).

from ep.structures.no import No


class Pilha:
    def __init__(self):
        self.topo = None

    def vazia(self):
        return self.topo is None

    def push(self, valor):
        self.topo = No(valor, self.topo)

    def pop(self):
        if self.vazia():
            return None
        valor = self.topo.valor
        self.topo = self.topo.proximo
        return valor

    def ver_topo(self):
        if self.vazia():
            return None
        return self.topo.valor

    def tamanho(self):
        n = 0
        atual = self.topo
        while atual is not None:
            n = n + 1
            atual = atual.proximo
        return n

    def para_lista(self):
        saida = []
        atual = self.topo
        while atual is not None:
            saida.append(atual.valor)
            atual = atual.proximo
        return saida