from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from .extensions import db

class Usuario(db.Model):

    __tablename__ = "usuarios"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nome = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    senha_hash = db.Column(
        db.String(255),
        nullable=False
    )

    def definir_senha(self, senha):
        self.senha_hash = generate_password_hash(senha)

    def verificar_senha(self, senha):
        return check_password_hash(
            self.senha_hash,
            senha
        )

class Autor(db.Model):

    __tablename__ = "autores"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nome = db.Column(
        db.String(120),
        nullable=False
    )

    nacionalidade = db.Column(
        db.String(80)
    )

    biografia = db.Column(
        db.Text
    )

    livros = db.relationship(
        "Livro",
        back_populates="autor",
        lazy=True
    )

    def to_dict(self):

        return {
            "id": self.id,
            "nome": self.nome,
            "nacionalidade": self.nacionalidade,
            "biografia": self.biografia
        }

class Livro(db.Model):

    __tablename__ = "livros"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    titulo = db.Column(
        db.String(180),
        nullable=False
    )

    ano_publicacao = db.Column(
        db.Integer
    )

    genero = db.Column(
        db.String(80)
    )

    autor_id = db.Column(
        db.Integer,
        db.ForeignKey("autores.id"),
        nullable=False
    )

    autor = db.relationship(
        "Autor",
        back_populates="livros"
    )

    def to_dict(self):

        return {
            "id": self.id,
            "titulo": self.titulo,
            "ano_publicacao": self.ano_publicacao,
            "genero": self.genero,
            "autor_id": self.autor_id,
            "autor": self.autor.nome
        }