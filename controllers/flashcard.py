from flask import Blueprint, render_template, request, redirect, url_for, session
from models import db, Baralho, Flashcard
from funcoes import validar_flashcard

flashcard_bp = Blueprint("flashcard", __name__)


@flashcard_bp.route("/flashcards")
def listar():

    if "id_usuario" not in session:
        return redirect(url_for("usuario.login"))

    baralhos = Baralho.query.filter_by(
        id_usuario=session["id_usuario"]
    ).all()

    consulta = Flashcard.query.join(Baralho).filter(
        Baralho.id_usuario == session["id_usuario"]
    )

    id_baralho = request.args.get("id_baralho", type=int)

    if id_baralho is not None:
        consulta = consulta.filter(
            Flashcard.id_baralho == id_baralho
        )

    flashcards = consulta.all()

    return render_template(
        "flashcards/index.html",
        flashcards=flashcards,
        baralhos=baralhos,
        id_baralho=id_baralho
    )

@flashcard_bp.route("/flashcards/criar", methods=["GET", "POST"])
def criar():

    if "id_usuario" not in session:
        return redirect(url_for("usuario.login"))

    baralhos = Baralho.query.filter_by(
        id_usuario=session["id_usuario"]
    ).all()

    erro = None

    if request.method == "POST":
        pergunta = request.form.get("pergunta", "").strip()
        resposta = request.form.get("resposta", "").strip()
        id_baralho = request.form.get("id_baralho", type=int)

        erro = validar_flashcard(pergunta, resposta)

        if erro is None:

            baralho = Baralho.query.filter_by(
                id_baralho=id_baralho,
                id_usuario=session["id_usuario"]
            ).first()

            if baralho is None:
                erro = "Selecione um baralho válido."

            else:
                novo_flashcard = Flashcard(
                    pergunta=pergunta,
                    resposta=resposta,
                    id_baralho=id_baralho
                )

                db.session.add(novo_flashcard)
                db.session.commit()

                return redirect(url_for("flashcard.listar"))

    return render_template(
        "flashcards/formulario.html",
        baralhos=baralhos,
        erro=erro,
        flashcard=None
    )


@flashcard_bp.route("/flashcards/editar/<int:id>", methods=["GET", "POST"])
def editar(id):

    if "id_usuario" not in session:
        return redirect(url_for("usuario.login"))

    flashcard = Flashcard.query.join(Baralho).filter(
        Flashcard.id_flashcard == id,
        Baralho.id_usuario == session["id_usuario"]
    ).first_or_404()

    baralhos = Baralho.query.filter_by(
        id_usuario=session["id_usuario"]
    ).all()

    erro = None

    if request.method == "POST":

        pergunta = request.form.get("pergunta", "").strip()
        resposta = request.form.get("resposta", "").strip()
        id_baralho = request.form.get("id_baralho", type=int)

        erro = validar_flashcard(pergunta, resposta)

        if erro is None:

            baralho = Baralho.query.filter_by(
                id_baralho=id_baralho,
                id_usuario=session["id_usuario"]
            ).first()

            if baralho is None:
                erro = "Selecione um baralho válido."

            else:
                flashcard.pergunta = pergunta
                flashcard.resposta = resposta
                flashcard.id_baralho = id_baralho

                db.session.commit()

                return redirect(url_for("flashcard.listar"))

    return render_template(
        "flashcards/formulario.html",
        flashcard=flashcard,
        baralhos=baralhos,
        erro=erro
    )


@flashcard_bp.route("/flashcards/excluir/<int:id>", methods=["GET", "POST"])
def excluir(id):

    if "id_usuario" not in session:
        return redirect(url_for("usuario.login"))

    flashcard = Flashcard.query.join(Baralho).filter(
        Flashcard.id_flashcard == id,
        Baralho.id_usuario == session["id_usuario"]
    ).first_or_404()

    if request.method == "POST":

        db.session.delete(flashcard)
        db.session.commit()

        return redirect(url_for("flashcard.listar"))

    return render_template(
        "flashcards/excluir.html",
        flashcard=flashcard
    )

@flashcard_bp.route("/baralhos/estudar/<int:id>")
def estudar(id):

    if "id_usuario" not in session:
        return redirect(url_for("usuario.login"))

    baralho = Baralho.query.filter_by(
        id_baralho=id,
        id_usuario=session["id_usuario"]
    ).first_or_404()

    flashcards = Flashcard.query.filter_by(
        id_baralho=id
    ).order_by(Flashcard.id_flashcard).all()

    total = len(flashcards)

    pagina = request.args.get("pagina", 0, type=int)

    if pagina < 0:
        pagina = 0

    flashcard = None

    if pagina < total:
        flashcard = flashcards[pagina]

    return render_template(
        "flashcards/estudar.html",
        baralho=baralho,
        flashcard=flashcard,
        pagina=pagina,
        total=total
    )