from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.security import generate_password_hash
from models import db, Usuario
from funcoes import validar_usuario

usuario_bp = Blueprint("usuario", __name__)

@usuario_bp.route("/cadastro", methods=["GET","POST"])
def cadastro():

    erro = None

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")

        erro = validar_usuario(nome, email, senha)

        if erro is None:
            usuario = Usuario.query.filter_by(email=email).first()

            if usuario:
                erro = "Este e-mail já está cadastrado."

            else:

                novo_usuario = Usuario(
                    nome=nome,
                    email=email,
                    senha=generate_password_hash(senha)
                )

                db.session.add(novo_usuario)
                db.session.commit()

                return redirect(url_for("usuario.cadastro", sucesso=1))

    return render_template("usuario/cadastro.html", erro=erro)