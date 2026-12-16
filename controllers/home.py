from flask import Blueprint, render_template, session, redirect, url_for

home_bp = Blueprint("home", __name__)

@home_bp.route("/")
def index():
    if "id_usuario" not in session:
        return redirect(url_for("usuario.login"))
    
    return render_template("index.html")