
from app.models.tabela_hash import TabelaHash
from app.services.grafo import Grafo
from app.services.floyd_warshall import FloydWarshall


def test_inserir_e_buscar_tabela_hash():
    tabela = TabelaHash()

    tabela.inserir(1, {"nome": "João"})

    resultado = tabela.buscar(1)

    assert resultado == {"nome": "João"}


def test_remover_tabela_hash():
    tabela = TabelaHash()

    tabela.inserir(1, {"nome": "Maria"})
    tabela.remover(1)

    assert tabela.buscar(1) is None


def test_adicionar_rua_grafo():
    grafo = Grafo()

    grafo.adicionar_rua("Centro", "Hospital", 5)

    assert grafo.listar_conexoes("Centro")["Hospital"] == 5
    assert grafo.listar_conexoes("Hospital")["Centro"] == 5


def test_menor_caminho_floyd_warshall():
    grafo = Grafo()

    grafo.adicionar_rua("Centro", "Hospital", 5)
    grafo.adicionar_rua("Centro", "Escola", 4)
    grafo.adicionar_rua("Hospital", "Prefeitura", 2)
    grafo.adicionar_rua("Escola", "Prefeitura", 6)

    algoritmo = FloydWarshall(grafo)
    distancias = algoritmo.calcular()

    caminho = algoritmo.obter_caminho("Centro", "Prefeitura")

    assert distancias["Centro"]["Prefeitura"] == 7
    assert caminho == ["Centro", "Hospital", "Prefeitura"]

