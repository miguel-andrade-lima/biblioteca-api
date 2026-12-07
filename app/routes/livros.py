from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.extensions import db
from app.models import Livro, Autor

livros_bp = Blueprint("livros", __name__)


@livros_bp.route("/", methods=["GET"])
def listar_livros():
    livros = Livro.query.all()

    return jsonify({
        "livros": [livro.to_dict() for livro in livros]
    }), 200


@livros_bp.route("/<int:id>", methods=["GET"])
def buscar_livro(id):
    livro = db.session.get(Livro, id)

    if not livro:
        return jsonify({"erro": "Livro não encontrado"}), 404

    return jsonify(livro.to_dict()), 200


@livros_bp.route("/", methods=["POST"])
@jwt_required()
def criar_livro():
    dados = request.get_json()

    if not dados:
        return jsonify({"erro": "Envie os dados do livro"}), 400

    campos = ["titulo", "ano_publicacao", "genero", "autor_id"]

    for campo in campos:
        if campo not in dados:
            return jsonify({"erro": f"Campo obrigatório: {campo}"}), 400

    autor = db.session.get(Autor, dados["autor_id"])

    if not autor:
        return jsonify({"erro": "Autor não encontrado"}), 404

    livro = Livro(
        titulo=dados["titulo"],
        ano_publicacao=dados["ano_publicacao"],
        genero=dados["genero"],
        autor_id=dados["autor_id"]
    )

    db.session.add(livro)
    db.session.commit()

    return jsonify({
        "mensagem": "Livro cadastrado com sucesso!",
        "livro": livro.to_dict()
    }), 201


@livros_bp.route("/<int:id>", methods=["PUT"])
@jwt_required()
def atualizar_livro(id):
    livro = db.session.get(Livro, id)

    if not livro:
        return jsonify({"erro": "Livro não encontrado"}), 404

    dados = request.get_json() or {}

    if "autor_id" in dados:
        autor = db.session.get(Autor, dados["autor_id"])

        if not autor:
            return jsonify({"erro": "Autor não encontrado"}), 404

        livro.autor_id = dados["autor_id"]

    if "titulo" in dados:
        livro.titulo = dados["titulo"]

    if "ano_publicacao" in dados:
        livro.ano_publicacao = dados["ano_publicacao"]

    if "genero" in dados:
        livro.genero = dados["genero"]

    db.session.commit()

    return jsonify({
        "mensagem": "Livro atualizado com sucesso!",
        "livro": livro.to_dict()
    }), 200


@livros_bp.route("/<int:id>", methods=["DELETE"])
@jwt_required()
def excluir_livro(id):
    livro = db.session.get(Livro, id)

    if not livro:
        return jsonify({"erro": "Livro não encontrado"}), 404

    db.session.delete(livro)
    db.session.commit()

    return jsonify({
        "mensagem": "Livro excluído com sucesso!"
    }), 200