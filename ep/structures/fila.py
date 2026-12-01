# Fila ligada (primeiro a entrar, primeiro a sair).

from ep.structures.no import No


class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def vazia(self):
        return self.inicio is None

    def enqueue(self, valor):
        novo = No(valor)
        if self.fim is None:
            self.inicio = novo
            self.fim = novo
        else:
            self.fim.proximo = novo
            self.fim = novo

    def dequeue(self):
        if self.vazia():
            return None
        valor = self.inicio.valor
        self.inicio = self.inicio.proximo
        if self.inicio is None:
            self.fim = None
        return valor

    def frente(self):
        if self.vazia():
            return None
        return self.inicio.valor

    def inserir_no_inicio(self, valor):
        # Desfazer: volta evidência para o começo da fila.
        novo = No(valor, self.inicio)
        self.inicio = novo
        if self.fim is None:
            self.fim = novo

    def tamanho(self):
        n = 0
        atual = self.inicio
        while atual is not None:
            n = n + 1
            atual = atual.proximo
        return n

    def para_lista(self):
        saida = []
        atual = self.inicio
        while atual is not None:
            saida.append(atual.valor)
            atual = atual.proximo
        return saida

    def remover_ultimo(self):
        # Desfazer na fase 2.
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
        atual.proximo = None
        self.fim = atual
        return valor