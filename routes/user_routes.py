from flask import Blueprint, request, jsonify
from controllers.user_controller import (
    get_all_users,
    create_user,
    get_user_by_id
)

user_routes = Blueprint("user_routes", __name__)


@user_routes.route("/users", methods=["GET"])
def list_users():
    users = get_all_users()

    return jsonify({
        "data": users
    }), 200


@user_routes.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data:
        return jsonify({
            "error": "O corpo da requisição é obrigatório."
        }), 400

    if not data.get("name"):
        return jsonify({
            "error": "O campo 'name' é obrigatório."
        }), 400

    if not data.get("email"):
        return jsonify({
            "error": "O campo 'email' é obrigatório."
        }), 400

    new_user = create_user(data)

    return jsonify({
        "data": new_user
    }), 201


@user_routes.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = get_user_by_id(user_id)

    if user is None:
        return jsonify({
            "error": "Usuário não encontrado."
        }), 404

    return jsonify({
        "data": user
    }), 200