import click
from flask import Flask
from flask.cli import with_appcontext
from flasgger import Swagger
from src.controllers.blog_controller import blog_bp
from src.config.extensions import db

app =  Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config["SWAGGER"] = {
    "title": "Blog API",
    "uiversion": 3,
}

db.init_app(app)
Swagger(
    app,
    template={
        "info": {
            "title": "Blog API",
            "version": "1.0.0",
            "description": "API simples para gerenciamento de posts de blog.",
        }
    },
)

app.register_blueprint(blog_bp)

@click.command(name="init-db")
@with_appcontext
def init_db():
    db.create_all()
    click.echo("Banco de dados criado!")


app.cli.add_command(init_db)


if __name__ == "__main__":
    app.run(debug=True)

    
