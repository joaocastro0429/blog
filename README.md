# Blog API

API simples em Flask para gerenciamento de posts de blog, com persistencia em SQLite e documentacao interativa via Swagger.

## Funcionalidades

- Criar posts
- Listar todos os posts
- Atualizar posts existentes
- Remover posts
- Visualizar a documentacao da API no Swagger UI

## Tecnologias

- Python
- Flask
- Flask-SQLAlchemy
- SQLite

## Estrutura do projeto

```text
src/
  app.py
  config/
    extensions.py
  controllers/
    blog_controller.py
  models/
    blog.py
instance/
  blog.db
```

## Como executar

### 1. Criar e ativar um ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Instalar as dependencias

```bash
pip install flask flask-sqlalchemy flasgger click
```

### 3. Inicializar o banco de dados

```bash
flask --app src.app init-db
```

### 4. Iniciar a aplicacao

```bash
flask --app src.app run --debug
```

Se preferir, tambem e possivel executar:

```bash
python -m src.app
```

## Swagger

Com a aplicacao rodando, a documentacao interativa ficara disponivel em:

```text
http://127.0.0.1:5000/apidocs/
```

## Endpoints

### `GET /post`

Retorna todos os posts cadastrados.

Resposta de exemplo:

```json
[
  {
    "id": 1,
    "title": "Meu primeiro post",
    "description": "Conteudo inicial do blog",
    "created_at": "2026-03-30T10:00:00"
  }
]
```

### `POST /post`

Cria um novo post.

Body de exemplo:

```json
{
  "title": "Novo post",
  "description": "Texto do novo post"
}
```

Resposta de sucesso:

```json
{
  "message": "Post criado com sucesso"
}
```

### `PUT /post/<id>`

Atualiza um post existente.

Body de exemplo:

```json
{
  "title": "Titulo atualizado",
  "description": "Descricao atualizada"
}
```

### `DELETE /post/<id>`

Remove um post existente.

## Observacoes

- O banco de dados padrao e `instance/blog.db`.
- A rota `POST /post` impede a criacao de posts duplicados com o mesmo `title` e `description`.
- Os campos `title` e `description` sao obrigatorios na criacao.
