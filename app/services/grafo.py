
class Grafo:
    def __init__(self):
        self.vertices = {}

    def adicionar_ponto(self, ponto):
        if ponto not in self.vertices:
            self.vertices[ponto] = {}

    def adicionar_rua(self, origem, destino, distancia):
        self.adicionar_ponto(origem)
        self.adicionar_ponto(destino)

        self.vertices[origem][destino] = distancia
        self.vertices[destino][origem] = distancia

    def listar_pontos(self):
        return self.vertices

    def listar_conexoes(self, ponto):
        return self.vertices.get(ponto, {})
