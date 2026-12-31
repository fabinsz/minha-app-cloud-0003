import os

from flask import Flask, jsonify, request

app = Flask(__name__)
ALUNO_ID = "aluno-0003"
ITENS = {}


@app.after_request
def identificar_lab(resposta):
    resposta.headers["X-Aluno-Id"] = ALUNO_ID
    return resposta


@app.get("/health")
def health():
    return jsonify({"status": "ok", "aluno_id": ALUNO_ID}), 200


@app.put("/itens/<item_id>")
def upsert_item(item_id):
    dados = request.get_json(silent=True)
    if not isinstance(dados, dict) or "nome" not in dados:
        return jsonify({"erro": "campo 'nome' obrigatorio"}), 400

    nome = dados["nome"]
    if not isinstance(nome, str) or not nome.strip():
        return jsonify({"erro": "campo 'nome' deve ser um texto nao vazio"}), 400

    item = {"id": item_id, "nome": nome}
    # Armazenamento didático do Lab 1. A API não mantém sessões de clientes.
    ITENS[item_id] = item
    return jsonify(item), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8080")))
