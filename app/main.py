
from app.services.grafo import Grafo

bairro = Grafo()

bairro.adicionar_rua("Centro", "Hospital", 5)
bairro.adicionar_rua("Centro", "Escola", 4)
bairro.adicionar_rua("Hospital", "Escola", 3)
bairro.adicionar_rua("Hospital", "Prefeitura", 2)
bairro.adicionar_rua("Escola", "Prefeitura", 6)

print("Mapa do bairro:")
print(bairro.listar_pontos())

print("\nRuas conectadas ao Centro:")
print(bairro.listar_conexoes("Centro"))
