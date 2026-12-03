
# Bairro em Dia — Python

Sistema de gerenciamento de ocorrências urbanas e cálculo de rotas entre pontos de um bairro.

## Objetivo

O projeto utiliza estruturas de dados e algoritmos para representar locais de um bairro, cadastrar ocorrências e calcular os menores caminhos entre diferentes pontos.

## Tecnologias utilizadas

- Python 3.13
- FastAPI
- Uvicorn
- Pytest

## Estruturas de dados

### Tabela Hash
Utilizada para armazenar e consultar ocorrências por identificador, por meio de dicionários do Python.

### Grafo ponderado
Representa os pontos do bairro como vértices e as ruas como arestas, utilizando as distâncias como pesos.

## Algoritmo

Foi implementado o algoritmo de Floyd-Warshall, baseado em programação dinâmica, para calcular os menores caminhos entre todos os pontos do grafo.

Complexidade de tempo: O(V³), sendo V o número de vértices.

## Funcionalidades

- Consultar pontos do bairro.
- Calcular a menor rota entre dois pontos.
- Cadastrar ocorrências.
- Consultar ocorrências cadastradas.

## Como executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Inicie a aplicação:

```bash
python -m uvicorn app.main:app --reload
```

Acesse a documentação interativa:

http://127.0.0.1:8000/docs

## Testes automatizados

Execute:

```bash
python -m pytest -v
```

Os testes verificam a tabela hash, o grafo e o algoritmo de Floyd-Warshall.

## Autor

Murilo Henrique Vieira Cruz  
RM: 563743


## Como funciona a Programação Dinâmica

O projeto utiliza o algoritmo de Floyd-Warshall para encontrar os menores caminhos entre todos os pontos do bairro.

O algoritmo utiliza programação dinâmica porque resolve o problema considerando caminhos intermediários e aproveita os resultados já calculados para atualizar as menores distâncias.

Para cada combinação de origem e destino, verifica se passar por um terceiro ponto oferece uma distância menor.

A fórmula utilizada é:

D[i][j] = min(D[i][j], D[i][k] + D[k][j])

Onde:
- i representa o ponto de origem.
- j representa o ponto de destino.
- k representa o ponto intermediário.
- D representa a matriz de distâncias.

A complexidade de tempo do algoritmo é O(V³), sendo V a quantidade de vértices do grafo.
