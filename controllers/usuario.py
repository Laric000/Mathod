from flask import Blueprint, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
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

                return redirect(url_for("usuario.login", sucesso=1))

    return render_template("usuario/cadastro.html", erro=erro)

@usuario_bp.route("/login", methods=["GET", "POST"])
def login():
    if "id_usuario" in session:
        return redirect(url_for("home.index"))
    
    erro = None

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "")

        usuario = Usuario.query.filter_by(email=email).first()

        if usuario and check_password_hash(usuario.senha, senha):

            session.clear()

            session.permanente = True #sera responsavel por deixar a sessao permanente

            session["id_usuario"] = usuario.id_usuario
            session["nome"] = usuario.nome

            return redirect(url_for("home.index"))

        else:
            erro = "E-mail ou senha incorretos."

    return render_template("usuario/login.html", erro=erro)

@usuario_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()

    return redirect(url_for("usuario.login"))