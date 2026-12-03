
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
