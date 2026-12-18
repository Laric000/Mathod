from app import app
from models import db, Usuario, Baralho, Flashcard
from werkzeug.security import generate_password_hash


def criar_usuario(nome, email):
    usuario = Usuario(
        nome=nome,
        email=email,
        senha=generate_password_hash("Mathod123")
    )

    db.session.add(usuario)
    db.session.flush()

    return usuario


def criar_baralho(usuario, titulo, descricao):
    baralho = Baralho(
        titulo=titulo,
        descricao=descricao,
        id_usuario=usuario.id_usuario
    )

    db.session.add(baralho)
    db.session.flush()

    return baralho


def criar_flashcard(baralho, pergunta, resposta):
    flashcard = Flashcard(
        pergunta=pergunta,
        resposta=resposta,
        id_baralho=baralho.id_baralho
    )

    db.session.add(flashcard)


with app.app_context():

    db.create_all()

    # Primeiro usuário
    if Usuario.query.filter_by(email="ana@example.com").first() is None:

        ana = criar_usuario("Ana", "ana@example.com")

        geometria = criar_baralho(
            ana, "Geometria", "Estudo de figuras geométricas"
        )

        funcoes = criar_baralho(
            ana, "Funções", "Estudo de funções matemáticas"
        )

        criar_baralho(
            ana, "Trigonometria", "Baralho ainda sem cartões"
        )

        criar_flashcard(
            geometria,
            "Qual é a fórmula da área do quadrado?",
            "A = lado²"
        )

        criar_flashcard(
            geometria,
            "Qual é a fórmula da área do triângulo?",
            "A = (base × altura) / 2"
        )

        criar_flashcard(
            funcoes,
            "Qual é a forma geral de uma função afim?",
            "f(x) = ax + b"
        )

    # Segundo usuário
    if Usuario.query.filter_by(email="pedro@example.com").first() is None:

        pedro = criar_usuario("Pedro", "pedro@example.com")

        aritmetica = criar_baralho(
            pedro, "Aritmética", "Operações matemáticas básicas"
        )

        criar_flashcard(
            aritmetica,
            "Quanto é 8 × 7?",
            "56"
        )

    db.session.commit()

    print("Dados fictícios cadastrados com sucesso!")