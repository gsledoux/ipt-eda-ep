# Grafo não dirigido — vizinhos em dicionário.


class Grafo:
    def __init__(self):
        self.adj = {}

    def add_vertice(self, nome):
        if nome not in self.adj:
            self.adj[nome] = []

    def add_aresta(self, a, b):
        self.add_vertice(a)
        self.add_vertice(b)
        if b not in self.adj[a]:
            self.adj[a].append(b)
        if a not in self.adj[b]:
            self.adj[b].append(a)

    def vizinhos(self, vertice):
        return self.adj.get(vertice, [])[:]

    def vertices(self):
        return list(self.adj.keys())