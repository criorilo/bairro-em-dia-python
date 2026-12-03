
class TabelaHash:
    def __init__(self):
        self.dados = {}

    def inserir(self, identificador, valor):
        self.dados[identificador] = valor

    def buscar(self, identificador):
        return self.dados.get(identificador)

    def remover(self, identificador):
        return self.dados.pop(identificador, None)

    def listar(self):
        return self.dados
