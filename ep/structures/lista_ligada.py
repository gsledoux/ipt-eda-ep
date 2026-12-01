# Lista ligada simples (só próximo). Custódia com poucos itens.

from ep.structures.no import No


class ListaLigada:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def vazia(self):
        return self.inicio is None

    def inserir_fim(self, valor):
        novo = No(valor)
        if self.fim is None:
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.proximo = novo
            self.fim = novo

    def remover_fim(self):
        if self.vazia():
            return None
        if self.inicio == self.fim:
            valor = self.inicio.valor
            self.inicio = None
            self.fim = None
            return valor
        atual = self.inicio
        while atual.proximo != self.fim:
            atual = atual.proximo
        valor = self.fim.valor
        self.fim = atual
        atual.proximo = None
        return valor

    def percorrer(self):
        saida = []
        atual = self.inicio
        while atual is not None:
            saida.append(atual.valor)
            atual = atual.proximo
        return saida

    def buscar(self, valor):
        atual = self.inicio
        while atual is not None:
            if atual.valor == valor:
                return True
            atual = atual.proximo
        return False

    def inicio_valor(self):
        if self.vazia():
            return None
        return self.inicio.valor

    def fim_valor(self):
        if self.vazia():
            return None
        return self.fim.valor