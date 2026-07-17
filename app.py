"""
app.py
Ponto de entrada da aplicação. Cria a instância do Flask,
inicializa o banco de dados e registra as rotas.
"""

from flask import Flask
import database
from routes import notas_bp


def criar_app():
    app = Flask(__name__)
    app.register_blueprint(notas_bp)
    return app


if __name__ == "__main__":
    database.inicializar_banco()
    app = criar_app()
    app.run(debug=True, port=5000)