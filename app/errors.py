from flask import jsonify
from werkzeug.exceptions import HTTPException
from sqlalchemy.exc import IntegrityError

from .extensions import db


def register_error_handlers(app):

    @app.errorhandler(HTTPException)
    def erro_http(error):

        return jsonify({
            "erro": error.name,
            "mensagem": error.description
        }), error.code

    @app.errorhandler(IntegrityError)
    def erro_integridade(error):

        db.session.rollback()

        app.logger.warning(
            "Erro de integridade: %s",
            error
        )

        return jsonify({
            "erro": "Erro de integridade",
            "mensagem": "Os dados enviados violam uma regra do banco de dados."
        }), 400

    @app.errorhandler(Exception)
    def erro_interno(error):

        db.session.rollback()

        app.logger.exception(error)

        return jsonify({
            "erro": "Erro interno",
            "mensagem": "Ocorreu um erro inesperado."
        }), 500