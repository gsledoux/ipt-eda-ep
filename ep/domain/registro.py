# Registro fictício de auditoria.


def compara_auditoria(a, b):
    # Ordem do lote: zona, seção, horário.
    if a.zona != b.zona:
        return -1 if a.zona < b.zona else 1
    if a.secao != b.secao:
        return -1 if a.secao < b.secao else 1
    if a.timestamp != b.timestamp:
        return -1 if a.timestamp < b.timestamp else 1
    return 0


class Registro:
    def __init__(self, id_registro, zona, secao, opcao, timestamp, status):
        self.id_registro = id_registro
        self.zona = zona
        self.secao = secao
        self.opcao = opcao
        self.timestamp = timestamp
        self.status = status

    def __repr__(self):
        return "Registro(%s)" % self.id_registro