from flask import Flask, jsonify

from .extensions import db, jwt

from .routes.auth import auth_bp
from .routes.autores import autores_bp
from .routes.livros import livros_bp

from .errors import register_error_handlers


def create_app():

    app = Flask(__name__)

    app.config.from_object("app.config.Config")

    db.init_app(app)

    jwt.init_app(app)

    app.register_blueprint(
        auth_bp,
        url_prefix="/api/auth"
    )

    app.register_blueprint(
        autores_bp,
        url_prefix="/api/autores"
    )

    app.register_blueprint(
        livros_bp,
        url_prefix="/api/livros"
    )

    register_error_handlers(app)

    @app.get("/")
    def inicio():

        return jsonify({
            "mensagem": "API da Biblioteca funcionando!"
        }), 200

    with app.app_context():
        db.create_all()

    return app