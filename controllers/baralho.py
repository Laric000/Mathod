from flask import Blueprint, render_template, request, redirect, url_for, session
from models import db, Baralho
from funcoes import validar_baralho

baralho_bp = Blueprint("baralho", __name__)

@baralho_bp.route("/baralhos")
def listar():

    if "id_usuario" not in session:
        return redirect(url_for("usuario.login"))

    baralhos = Baralho.query.filter_by(
        id_usuario=session["id_usuario"]
    ).all()

    return render_template("baralhos/index.html", baralhos=baralhos)

@baralho_bp.route("/baralhos/criar", methods=["GET", "POST"])
def criar():

    if "id_usuario" not in session:
        return redirect(url_for("usuario.login"))

    erro = None

    if request.method == "POST":

        titulo = request.form.get("titulo", "").strip()
        descricao = request.form.get("descricao", "").strip()

        erro = validar_baralho(titulo)

        if erro is None:

            baralho = Baralho.query.filter_by(
                titulo=titulo,
                id_usuario=session["id_usuario"]
            ).first()

            if baralho:
                erro = "Você já possui um baralho com esse título."

            else:
                novo_baralho = Baralho(
                    titulo=titulo,
                    descricao=descricao,
                    id_usuario=session["id_usuario"]
                )

                db.session.add(novo_baralho)
                db.session.commit()

                return redirect(url_for("baralho.listar"))

    return render_template("baralhos/formulario.html", erro=erro)