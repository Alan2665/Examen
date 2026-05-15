from flask import Flask
from dotenv import load_dotenv

load_dotenv()

from config import Config

from models.profesor_model import db

from routes.profesor_routes import profesor_bp
from routes.horario_routes import horario_bp

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()

app.register_blueprint(profesor_bp)
app.register_blueprint(horario_bp)

if __name__ == '__main__':
    app.run(debug=True)