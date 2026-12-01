# Árvore AVL — guarda chaves de estado sem desbalancear.


class NoAVL:
    def __init__(self, chave):
        self.chave = chave
        self.esq = None
        self.dir = None
        self.altura = 0


def _altura(no):
    if no is None:
        return -1
    return no.altura


def _atualiza_altura(no):
    no.altura = max(_altura(no.esq), _altura(no.dir)) + 1


def _fator(no):
    if no is None:
        return 0
    return _altura(no.esq) - _altura(no.dir)


class ArvoreAVL:
    def __init__(self):
        self.raiz = None
        self.rotacoes = []

    def buscar(self, chave):
        return self._buscar(self.raiz, chave)

    def _buscar(self, no, chave):
        if no is None:
            return False
        if chave == no.chave:
            return True
        if chave < no.chave:
            return self._buscar(no.esq, chave)
        return self._buscar(no.dir, chave)

    def inserir(self, chave):
        self.raiz, inseriu = self._inserir(self.raiz, chave)
        return inseriu

    def _inserir(self, no, chave):
        if no is None:
            return NoAVL(chave), True
        if chave == no.chave:
            return no, False
        inseriu = False
        if chave < no.chave:
            no.esq, inseriu = self._inserir(no.esq, chave)
            if inseriu and _fator(no) == 2:
                if chave < no.esq.chave:
                    no = self._rotacao_direita(no, "RD")
                else:
                    no = self._rotacao_esquerda_direita(no, "RED")
        else:
            no.dir, inseriu = self._inserir(no.dir, chave)
            if inseriu and _fator(no) == -2:
                if chave > no.dir.chave:
                    no = self._rotacao_esquerda(no, "RE")
                else:
                    no = self._rotacao_direita_esquerda(no, "RDE")
        _atualiza_altura(no)
        return no, inseriu

    def _rotacao_direita(self, p, nome):
        u = p.esq
        p.esq = u.dir
        u.dir = p
        _atualiza_altura(p)
        _atualiza_altura(u)
        self.rotacoes.append(nome)
        return u

    def _rotacao_esquerda(self, p, nome):
        u = p.dir
        p.dir = u.esq
        u.esq = p
        _atualiza_altura(p)
        _atualiza_altura(u)
        self.rotacoes.append(nome)
        return u

    def _rotacao_esquerda_direita(self, p, nome):
        p.esq = self._rotacao_esquerda(p.esq, "RE-RD")
        return self._rotacao_direita(p, nome)

    def _rotacao_direita_esquerda(self, p, nome):
        p.dir = self._rotacao_direita(p.dir, "RD-RE")
        return self._rotacao_esquerda(p, nome)

    def altura(self):
        return _altura(self.raiz)