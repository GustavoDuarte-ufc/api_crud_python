# API de Personagens

API REST para cadastro, consulta, atualização e exclusão de personagens.
Desenvolvida em Python com FastAPI, validação de dados com Pydantic e
persistência em SQLite por meio do SQLModel.

## Tecnologias

-   Python 3.10+
-   FastAPI --- criação da API REST
-   Pydantic --- validação dos dados
-   SQLModel --- mapeamento objeto-relacional (ORM)
-   SQLite --- banco de dados relacional
-   Uvicorn --- servidor ASGI
-   Pytest e HTTPX --- testes automatizados

## Estrutura do projeto

``` text
atividade_crud/
├── main.py
├── requirements.txt
├── database.db          # Gerado automaticamente
├── src/
│   ├── database/
│   │   ├── conn.py
│   │   └── model.py
│   ├── schema/
│   │   └── usuario.py
│   └── service/
│       └── crud.py
└── tests/
    ├── conftest.py
    └── test_crud.py
```

## Instalação

Abra o terminal na raiz do projeto, onde está o arquivo `main.py`.

### 1. Criar o ambiente virtual

``` bash
python -m venv venv
```

### 2. Ativar o ambiente virtual

Windows (PowerShell):

``` powershell
.\venv\Scripts\Activate.ps1
```

Linux ou macOS:

``` bash
source venv/bin/activate
```

### 3. Instalar as dependências

``` bash
python -m pip install -r requirements.txt
```

Caso o arquivo `requirements.txt` ainda não exista, crie-o com o
seguinte conteúdo e execute o comando acima:

``` text
fastapi
uvicorn
pydantic>=2
sqlmodel>=0.0.16
pytest
httpx
```

## Executando a API

``` bash
python -m uvicorn main:app --reload
```

A API estará disponível em `http://127.0.0.1:8000`.

-   Swagger UI: http://127.0.0.1:8000/docs
-   ReDoc: http://127.0.0.1:8000/redoc

Para encerrar o servidor, pressione `Ctrl + C`.

## Endpoints

  ---------------------------------------------------------------------------
  Método            Rota                  Descrição         Status esperado
  ----------------- --------------------- ----------------- -----------------
  POST              `/personagens`        Cadastra um       201
                                          personagem        

  GET               `/personagens`        Lista todos os    200
                                          personagens, com  
                                          filtro opcional   
                                          por casa          

  GET               `/personagens/{id}`   Busca um          200 ou 404
                                          personagem pelo   
                                          ID                

  PUT               `/personagens/{id}`   Atualiza um       200 ou 404
                                          personagem        

  DELETE            `/personagens/{id}`   Remove um         204 ou 404
                                          personagem        
  ---------------------------------------------------------------------------

Requisições com dados inválidos também podem retornar 422. Falhas
internas podem retornar 500.

### POST /personagens

Cadastra um novo personagem. Exemplo de corpo JSON:

``` json
{
  "nome": "Arya Stark",
  "casa": "Stark",
  "titulo": "Ninguém",
  "idade": 18,
  "vivo": true
}
```

Resposta esperada: `201 Created`.

``` json
{
  "id": 1,
  "nome": "Arya Stark",
  "casa": "Stark",
  "titulo": "Ninguém",
  "idade": 18,
  "vivo": true
}
```

O ID é gerado automaticamente e pode variar.

### GET /personagens

Retorna uma lista de personagens com status `200 OK`.

Para filtrar por casa, utilize o parâmetro opcional `casa`:

``` http
GET /personagens?casa=Stark
```

Se não houver registros correspondentes, retorna `200 OK` com uma lista
vazia (`[]`).

### GET /personagens/{id}

Exemplo: `GET /personagens/1`.

Retorna o personagem com status `200 OK` ou `404 Not Found` caso não
exista.

### PUT /personagens/{id}

Exemplo: `PUT /personagens/1`.

Envie todos os campos obrigatórios no corpo da requisição:

``` json
{
  "nome": "Arya Stark",
  "casa": "Stark",
  "titulo": "Ninguém",
  "idade": 18,
  "vivo": true
}
```

Retorna o personagem atualizado com status `200 OK` ou `404 Not Found`
caso não exista.

### DELETE /personagens/{id}

Exemplo: `DELETE /personagens/1`.

Retorna `204 No Content` (sem corpo na resposta) em caso de sucesso ou
`404 Not Found` caso não exista.

## Validação dos dados

-   `nome` e `casa`: strings obrigatórias e não vazias, inclusive após
    remover espaços externos.
-   `titulo`: string obrigatória.
-   `idade`: inteiro obrigatório, maior ou igual a zero.
-   `vivo`: booleano obrigatório.

Dados inválidos são rejeitados pelo Pydantic com status `422`.

Exemplo de resposta para um personagem inexistente (`404`):

``` json
{
  "detail": "Personagem não encontrado."
}
```

## Persistência dos dados

O SQLModel utiliza um arquivo SQLite chamado `database.db`, criado na
raiz do projeto durante a inicialização da aplicação. As operações de
escrita são confirmadas com `session.commit()`, mantendo os registros
disponíveis após reiniciar a API.

Para verificar, cadastre um personagem, encerre o servidor, inicie-o
novamente e consulte `GET /personagens`. Não exclua o arquivo do banco
se quiser preservar os dados.

## Testes automatizados

Execute na raiz do projeto:

``` bash
python -m pytest -v
```

Não é necessário iniciar o Uvicorn. Os testes utilizam o `TestClient` do
FastAPI e um banco SQLite temporário por teste, configurado em
`tests/conftest.py`.

Os cenários incluem cadastro, listagem, filtro por casa, busca por ID,
atualização, exclusão, registros inexistentes, validação de dados e
persistência entre requisições.

### Cobertura de testes (opcional)

``` bash
python -m pip install pytest-cov
python -m pytest --cov=src --cov=main --cov-report=term-missing
```

Para gerar um relatório HTML:

``` bash
python -m pytest --cov=src --cov=main --cov-report=html
```

Abra `htmlcov/index.html` no navegador.
