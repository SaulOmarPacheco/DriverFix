import os

from flask import Flask, render_template

from flask_sqlalchemy import SQLAlchemy

from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

from app.models import Producto

from app.routes.productos import producto_bp

with app.app_context():
    db.create_all()

app.register_blueprint(
    producto_bp,
    url_prefix='/productos'
)

@app.route('/')
def index():

    productos = Producto.query.all()

    return render_template(
        'index.html',
        productos=productos
    )