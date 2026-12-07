from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.extensions import db
from app.models import Autor

autores_bp = Blueprint("autores", __name__)


@autores_bp.route("/", methods=["GET"])
def listar_autores():
    autores = Autor.query.all()

    return jsonify({
        "autores": [autor.to_dict() for autor in autores]
    }), 200


@autores_bp.route("/<int:id>", methods=["GET"])
def buscar_autor(id):
    autor = db.session.get(Autor, id)

    if not autor:
        return jsonify({"erro": "Autor não encontrado"}), 404

    return jsonify(autor.to_dict()), 200


@autores_bp.route("/", methods=["POST"])
@jwt_required()
def criar_autor():
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Envie os dados do autor"}), 400

    if not dados.get("nome"):
        return jsonify({"erro": "O nome do autor é obrigatório"}), 400

    autor = Autor(
        nome=dados["nome"],
        nacionalidade=dados.get("nacionalidade"),
        biografia=dados.get("biografia")
    )

    db.session.add(autor)
    db.session.commit()

    return jsonify({
        "mensagem": "Autor cadastrado com sucesso!",
        "autor": autor.to_dict()
    }), 201


@autores_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
def atualizar_autor(id):
    autor = db.session.get(Autor, id)

    if not autor:
        return jsonify({"erro": "Autor não encontrado"}), 404

    dados = request.get_json() or {}

    if "nome" in dados:
        autor.nome = dados["nome"]

    if "nacionalidade" in dados:
        autor.nacionalidade = dados["nacionalidade"]

    if "biografia" in dados:
        autor.biografia = dados["biografia"]

    db.session.commit()

    return jsonify({
        "mensagem": "Autor atualizado com sucesso!",
        "autor": autor.to_dict()
    }), 200


@autores_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
def excluir_autor(id):
    autor = db.session.get(Autor, id)

    if not autor:
        return jsonify({"erro": "Autor não encontrado"}), 404

    if autor.livros:
        return jsonify({
            "erro": "Não é possível excluir um autor que possui livros cadastrados"
        }), 400

    db.session.delete(autor)
    db.session.commit()

    return jsonify({
        "mensagem": "Autor excluído com sucesso!"
    }), 200