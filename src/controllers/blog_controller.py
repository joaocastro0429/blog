from flask import Blueprint, request, jsonify
from http import HTTPStatus
from src.config.extensions import db
from src.models.blog import Blog

blog_bp = Blueprint("blog", __name__)

@blog_bp.route("/post", methods=["GET"])
def get_post():
    """
    Lista todos os posts
    ---
    tags:
      - Posts
    responses:
      200:
        description: Lista de posts retornada com sucesso
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              title:
                type: string
                example: Meu primeiro post
              description:
                type: string
                example: Conteudo inicial do blog
              created_at:
                type: string
                format: date-time
                example: "2026-03-30T10:00:00"
    """
    posts = Blog.query.all()
    return jsonify([
        {
            "id": post.id,
            "title": post.title,
            "description": post.description,
            "created_at": post.created_at.isoformat() if post.created_at else None,
        }
        for post in posts
    ]), HTTPStatus.OK

@blog_bp.route("/post", methods=["POST"])
def create_post():
    """
    Cria um novo post
    ---
    tags:
      - Posts
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - title
            - description
          properties:
            title:
              type: string
              example: Novo post
            description:
              type: string
              example: Texto do novo post
    responses:
      201:
        description: Post criado com sucesso
        schema:
          type: object
          properties:
            message:
              type: string
              example: Post criado com sucesso
      409:
        description: Já existe um post com o mesmo título e descrição
        schema:
          type: object
          properties:
            message:
              type: string
              example: Já existe um post com esse título e descrição
    """
    data = request.get_json()

    # 🔍 verifica se já existe
    existing_post = Blog.query.filter_by(
        title=data["title"],
        description=data["description"]
    ).first()

    if existing_post:
        return jsonify({
            "message": "Já existe um post com esse título e descrição"
        }), HTTPStatus.CONFLICT  # 409

    post = Blog(
        title=data["title"],
        description=data["description"]
    )

    db.session.add(post)
    db.session.commit()

    return jsonify({"message": "Post criado com sucesso"}), HTTPStatus.CREATED


@blog_bp.route("/post/<int:id>", methods=["PUT"])
def update(id):
    """
    Atualiza um post existente
    ---
    tags:
      - Posts
    parameters:
      - in: path
        name: id
        type: integer
        required: true
        description: ID do post
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            title:
              type: string
              example: Titulo atualizado
            description:
              type: string
              example: Descricao atualizada
    responses:
      200:
        description: Post atualizado com sucesso
        schema:
          type: object
          properties:
            message:
              type: string
              example: Post atualizado com sucesso
      404:
        description: Post não encontrado
        schema:
          type: object
          properties:
            message:
              type: string
              example: Post não encontrado
    """
    data = request.get_json()
    post = Blog.query.get(id)

    if not post:
        return jsonify({"message": "Post não encontrado"}), HTTPStatus.NOT_FOUND

    post.title = data.get("title", post.title)
    post.description = data.get("description", post.description)

    db.session.commit()

    return jsonify({"message": "Post atualizado com sucesso"}), HTTPStatus.OK


@blog_bp.route("/post/<int:id>", methods=["DELETE"])
def delete(id):
    """
    Remove um post
    ---
    tags:
      - Posts
    parameters:
      - in: path
        name: id
        type: integer
        required: true
        description: ID do post
    responses:
      204:
        description: Post removido com sucesso
      404:
        description: Post não encontrado
        schema:
          type: object
          properties:
            message:
              type: string
              example: Post não encontrado
    """
    post = Blog.query.get(id)

    if not post:
        return jsonify({"message": "Post não encontrado"}), HTTPStatus.NOT_FOUND

    db.session.delete(post)
    db.session.commit()

    return "", HTTPStatus.NO_CONTENT
