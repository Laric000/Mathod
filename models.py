from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Usuario(db.Model):
    id_usuario = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    senha = db.Column(db.String(255), nullable=False)

    baralhos = db.relationship("Baralho", backref="usuario")

class Baralho(db.Model):
    id_baralho = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text)
    id_usuario = db.Column(db.Integer, db.ForeignKey("usuario.id_usuario"), nullable=False)

    flashcards = db.relationship("Flashcard", backref="baralho")

class Flashcard(db.Model):
    id_flashcard = db.Column(db.Integer, primary_key=True)
    pergunta = db.Column(db.Text, nullable=False)
    resposta = db.Column(db.Text, nullable=False)
    id_baralho = db.Column(db.Integer, db.ForeignKey("baralho.id_baralho"), nullable=False)