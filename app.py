import os
import secrets

from flask import Flask
from datetime import timedelta
from controllers.home import home_bp
from controllers.usuario import usuario_bp
from controllers.baralho import baralho_bp
from controllers.flashcard import flashcard_bp
from models import db
from sqlalchemy import event
from sqlalchemy.engine import Engine
import sqlite3

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get("MATHOD_SECRET_KEY") or secrets.token_hex(32)
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=7)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///mathod.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


@event.listens_for(Engine, "connect")
def ativar_chaves_estrangeiras(conexao, registro):
    if isinstance(conexao, sqlite3.Connection):
        conexao.execute("PRAGMA foreign_keys = ON")
        
db.init_app(app)

app.register_blueprint(home_bp)
app.register_blueprint(usuario_bp)
app.register_blueprint(baralho_bp)
app.register_blueprint(flashcard_bp)
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)