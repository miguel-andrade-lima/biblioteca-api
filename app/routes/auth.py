from flask import Blueprint

from flask_jwt_extended import create_access_token

from sqlalchemy import select

from ..extensions import db
from ..models import Usuario
from ..utils import resposta, obter_json


auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/cadastro")
def cadastrar():

    dados = obter_json()

    if not dados:
        return resposta(
            mensagem="Envie um JSON válido.",
            status=400
        )

    nome = dados.get("nome", "").strip()
    email = dados.get("email", "").strip().lower()
    senha = dados.get("senha", "")

    if not nome or not email or len(senha) < 8:
        return resposta(
            mensagem="Preencha os campos corretamente. A senha deve ter pelo menos 8 caracteres.",
            status=400
        )

    usuario_existente = db.session.scalar(
        select(Usuario).where(
            Usuario.email == email
        )
    )

    if usuario_existente:
        return resposta(
            mensagem="E-mail já cadastrado.",
            status=409
        )

    usuario = Usuario(
        nome=nome,
        email=email
    )

    usuario.definir_senha(senha)

    db.session.add(usuario)

    db.session.commit()

    return resposta(
        {
            "id": usuario.id,
            "nome": usuario.nome,
            "email": usuario.email
        },
        "Usuário cadastrado com sucesso.",
        201
    )


@auth_bp.post("/login")
def login():

    dados = obter_json()

    if not dados:
        return resposta(
            mensagem="Envie um JSON válido.",
            status=400
        )

    email = dados.get("email", "").strip().lower()
    senha = dados.get("senha", "")

    usuario = db.session.scalar(
        select(Usuario).where(
            Usuario.email == email
        )
    )

    if not usuario or not usuario.verificar_senha(senha):
        return resposta(
            mensagem="E-mail ou senha inválidos.",
            status=401
        )

    token = create_access_token(
        identity=str(usuario.id)
    )

    return resposta(
        {
            "access_token": token,
            "tipo": "Bearer"
        },
        "Login realizado com sucesso."
    )