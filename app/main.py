
from fastapi import FastAPI, HTTPException
from app.services.grafo import Grafo
from app.services.floyd_warshall import FloydWarshall
from app.models.tabela_hash import TabelaHash

app = FastAPI(
    title="Bairro em Dia",
    description="API para consulta de rotas e ocorrências urbanas",
    version="1.0.0"
)

# Tabela hash de ocorrências
ocorrencias = TabelaHash()

# Criando o mapa
bairro = Grafo()

bairro.adicionar_rua("Centro", "Hospital", 5)
bairro.adicionar_rua("Centro", "Escola", 4)
bairro.adicionar_rua("Hospital", "Escola", 3)
bairro.adicionar_rua("Hospital", "Prefeitura", 2)
bairro.adicionar_rua("Escola", "Prefeitura", 6)

# Calculando os menores caminhos
algoritmo = FloydWarshall(bairro)
distancias = algoritmo.calcular()


@app.get("/")
def inicio():
    return {
        "projeto": "Bairro em Dia",
        "status": "API funcionando",
        "documentacao": "/docs"
    }


@app.get("/pontos")
def listar_pontos():
    return bairro.listar_pontos()


@app.get("/rotas/{origem}/{destino}")
def consultar_rota(origem: str, destino: str):
    if origem not in distancias or destino not in distancias[origem]:
        raise HTTPException(status_code=404, detail="Ponto não encontrado")

    caminho = algoritmo.obter_caminho(origem, destino)

    if caminho is None:
        raise HTTPException(status_code=404, detail="Não existe rota entre os pontos")

    return {
        "origem": origem,
        "destino": destino,
        "menor_caminho": caminho,
        "distancia_km": distancias[origem][destino]
    }


@app.post("/ocorrencias/{identificador}")
def cadastrar_ocorrencia(identificador: int, descricao: str, bairro_nome: str):
    if ocorrencias.buscar(identificador) is not None:
        raise HTTPException(status_code=409, detail="Ocorrência já cadastrada")

    ocorrencias.inserir(identificador, {
        "descricao": descricao,
        "bairro": bairro_nome
    })

    return {
        "mensagem": "Ocorrência cadastrada",
        "id": identificador
    }


@app.get("/ocorrencias")
def listar_ocorrencias():
    return ocorrencias.listar()
