"""
routes.py
Camada de rotas REST. Aqui vivem os endpoints HTTP que expõem o CRUD
de notas ao mundo externo. Esta camada:
  - recebe requisições HTTP (GET, POST, PUT, DELETE)
  - valida os dados de entrada
  - chama database.py para persistir/consultar dados
  - chama ai_sentiment.py para classificar o texto
  - devolve respostas em JSON com o status code HTTP correto
"""

from flask import Blueprint, request, jsonify
import database
import ai_sentiment

# Blueprint agrupa as rotas relacionadas a "notas", permitindo
# registrá-las no app.py de forma organizada.
notas_bp = Blueprint("notas", __name__)


@notas_bp.route("/notas", methods=["POST"])
def criar_nota():
    """Cria uma nova nota. Espera JSON: {"titulo": "...", "conteudo": "..."}"""
    dados = request.get_json(silent=True)

    if not dados or "titulo" not in dados or "conteudo" not in dados:
        return jsonify({"erro": "Campos 'titulo' e 'conteudo' são obrigatórios."}), 400

    titulo = dados["titulo"].strip()
    conteudo = dados["conteudo"].strip()

    if not titulo or not conteudo:
        return jsonify({"erro": "'titulo' e 'conteudo' não podem estar vazios."}), 400

    sentimento = ai_sentiment.classificar_sentimento(conteudo)
    id_nota = database.criar_nota(titulo, conteudo, sentimento)
    nota_criada = database.buscar_nota_por_id(id_nota)

    return jsonify(nota_criada), 201


@notas_bp.route("/notas", methods=["GET"])
def listar_notas():
    """Lista todas as notas cadastradas."""
    notas = database.listar_notas()
    return jsonify(notas), 200


@notas_bp.route("/notas/<int:id_nota>", methods=["GET"])
def buscar_nota(id_nota):
    """Busca uma nota específica pelo id."""
    nota = database.buscar_nota_por_id(id_nota)

    if nota is None:
        return jsonify({"erro": f"Nota com id {id_nota} não encontrada."}), 404

    return jsonify(nota), 200


@notas_bp.route("/notas/<int:id_nota>", methods=["PUT"])
def atualizar_nota(id_nota):
    """Atualiza título e/ou conteúdo de uma nota. Reclassifica o sentimento."""
    nota_existente = database.buscar_nota_por_id(id_nota)
    if nota_existente is None:
        return jsonify({"erro": f"Nota com id {id_nota} não encontrada."}), 404

    dados = request.get_json(silent=True)
    if not dados or "titulo" not in dados or "conteudo" not in dados:
        return jsonify({"erro": "Campos 'titulo' e 'conteudo' são obrigatórios."}), 400

    titulo = dados["titulo"].strip()
    conteudo = dados["conteudo"].strip()

    if not titulo or not conteudo:
        return jsonify({"erro": "'titulo' e 'conteudo' não podem estar vazios."}), 400

    sentimento = ai_sentiment.classificar_sentimento(conteudo)
    database.atualizar_nota(id_nota, titulo, conteudo, sentimento)
    nota_atualizada = database.buscar_nota_por_id(id_nota)

    return jsonify(nota_atualizada), 200


@notas_bp.route("/notas/<int:id_nota>", methods=["DELETE"])
def deletar_nota(id_nota):
    """Remove uma nota pelo id."""
    apagou = database.deletar_nota(id_nota)

    if not apagou:
        return jsonify({"erro": f"Nota com id {id_nota} não encontrada."}), 404

    return "", 204