from flask import Flask, request, jsonify

app = Flask(__name__)

# Estrutura de dados em memória
users = []
current_id = 1  # contador de IDs

# CREATE - Criar novo usuário
@app.route("/users", methods=["POST"])
def create_user():
    global current_id
    data = request.json

    # validação simples
    if not data or "nome" not in data or "email" not in data:
        return jsonify({"error": "Campos 'nome' e 'email' são obrigatórios"}), 400

    user = {
        "id": current_id,
        "nome": data["nome"],
        "email": data["email"]
    }
    users.append(user)
    current_id += 1
    return jsonify(user), 201


# READ ALL - Listar todos os usuários
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200


# READ SINGLE - Buscar usuário por ID
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "Usuário não encontrado"}), 404


# UPDATE - Atualizar usuário
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.json
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        # Atualiza apenas campos enviados
        if "nome" in data:
            user["nome"] = data["nome"]
        if "email" in data:
            user["email"] = data["email"]
        return jsonify(user), 200
    return jsonify({"error": "Usuário não encontrado"}), 404


# DELETE - Remover usuário
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    global users
    user = next((u for u in users if u["id"] == user_id), None)
    if user:
        users = [u for u in users if u["id"] != user_id]
        return jsonify({"message": "Usuário excluído com sucesso"}), 200
    return jsonify({"error": "Usuário não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)
