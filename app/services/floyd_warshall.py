
class FloydWarshall:
    def __init__(self, grafo):
        self.grafo = grafo
        self.distancias = {}
        self.proximos = {}

    def calcular(self):
        pontos = list(self.grafo.vertices.keys())

        # Inicializa as distâncias
        for origem in pontos:
            self.distancias[origem] = {}
            self.proximos[origem] = {}

            for destino in pontos:
                if origem == destino:
                    self.distancias[origem][destino] = 0
                    self.proximos[origem][destino] = destino
                elif destino in self.grafo.vertices[origem]:
                    self.distancias[origem][destino] = (
                        self.grafo.vertices[origem][destino]
                    )
                    self.proximos[origem][destino] = destino
                else:
                    self.distancias[origem][destino] = float("inf")
                    self.proximos[origem][destino] = None

        # Programação dinâmica: testa caminhos intermediários
        for intermediario in pontos:
            for origem in pontos:
                for destino in pontos:
                    nova_distancia = (
                        self.distancias[origem][intermediario]
                        + self.distancias[intermediario][destino]
                    )

                    if nova_distancia < self.distancias[origem][destino]:
                        self.distancias[origem][destino] = nova_distancia
                        self.proximos[origem][destino] = (
                            self.proximos[origem][intermediario]
                        )

        return self.distancias

    def obter_caminho(self, origem, destino):
        if origem not in self.proximos or destino not in self.proximos[origem]:
            return None

        if self.proximos[origem][destino] is None:
            return None

        caminho = [origem]

        while origem != destino:
            origem = self.proximos[origem][destino]
            caminho.append(origem)

        return caminho
