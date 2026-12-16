from flask import Flask
from controllers.home import home_bp
from controllers.usuario import usuario_bp
from models import db

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///mathod.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

app.register_blueprint(home_bp)
app.register_blueprint(usuario_bp)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)