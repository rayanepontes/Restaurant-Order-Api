# Recipe Book API

RESTful API para gerenciamento de receitas, desenvolvida com **FastAPI** e **Pydantic**.

O projeto tem como objetivo praticar os principais conceitos de desenvolvimento de APIs REST, incluindo criação, consulta, atualização e gerenciamento de recursos.

## Tecnologias

* Python
* FastAPI
* Pydantic
* Uvicorn
* Pytest
* HTTPX

## Estrutura do projeto

```text
Recipe-Book-Api/
│
├── app/
│   ├── main.py
│   ├── schemas.py
│   └── routes/
│       └── recipe.py
│
├── tests/
│   └── test_recipe.py
│
├── requirements.txt
└── README.md
```

## Funcionalidades

A API permite:
- Listar todas as receitas
- Buscar uma receita pelo ID
- Criar uma nova receita
- Atualizar uma receita existente
- Deletar uma receita
- Validar os dados enviados
- Retornar erros para recursos inexistentes ou dados inválidos

## Modelo de receita

Cada receita possui:

| Campo              | Tipo     | Descrição                      |
| ------------------ | -------- | ------------------------------ |
| `id`               | `int`    | Identificador único da receita |
| `name`             | `string` | Nome da receita                |
| `ingredients`      |`[list(str]` | Ingredientes                   |
| `recipe`           | `string` | Descrição do modo de preparo da receita           |
| `preparation_time` | `int`    | Tempo de preparo em minutos    |
| `difficulty`       | `string` | Nível de dificuldade           |

## 🔗 Endpoints

### Listar receitas

```http
GET /recipes/
```

Retorna todas as receitas cadastradas.

### Buscar uma receita

```http
GET /recipes/{recipe_id}
```

Retorna uma receita específica pelo seu ID.

### Criar uma receita

```http
POST /recipes/
```

Exemplo de requisição:

```json
{
  "name": "Ovos no Purgatório",
  "ingredients": [
    "2 ovos",
    "1 lata de tomate pelado"
  ],
  "recipe": "Cozinhe os ingredientes e adicione os ovos.",
  "preparation_time": 25,
  "difficulty": "Fácil"
}
```

### Atualizar uma receita

```http
PUT /recipes/{recipe_id}
```

Exemplo:

```json
{
  "name": "Bolo de Chocolate com Cobertura",
  "description": "Bolo de chocolate com cobertura de brigadeiro",
  "preparation_time": 60,
  "difficulty": "Médio"
}
```
### Deletar uma receita
```http
DELETE /recipes/{recipe_id}
```

## Como executar

Clone o repositório e entre na pasta do projeto:

```bash
git clone <URL_DO_REPOSITORIO>
cd Recipe-Book-Api
```

Crie e ative um ambiente virtual:

```bash
python -m venv venv
```

No Windows:

```bash
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a aplicação:

```bash
uvicorn app.main:app --reload
```

A API estará disponível em:

```text
http://127.0.0.1:8000
```

## Documentação

O FastAPI gera automaticamente uma documentação interativa.

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## Testes

Para executar os testes:

```bash
python -m pytest 
```

##  Status do projeto

Em desenvolvimento.

## Próximos passos
- Melhorar a cobertura de testes
- Adicionar testes para PUT e DELETE
- Implementar persistência dos dados em banco de dados
- Criar uma interface web para consumir a API

O projeto está sendo desenvolvido como prática de conceitos de **APIs REST, FastAPI, validação de dados e operações CRUD**.

