from http import HTTPStatus
from typing import Any, Dict

from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

from ..auth.service import authenticate, create_user
from ..models import User


bp = Blueprint("users", __name__, url_prefix="/users")


def _parse_json() -> Dict[str, Any]:
    return request.get_json(silent=True) or {}


def _missing_credentials_response():
    return jsonify({"error": "email e password são obrigatórios"}), HTTPStatus.BAD_REQUEST


def _conflict_response():
    return jsonify({"error": "email já cadastrado"}), HTTPStatus.CONFLICT


def _invalid_credentials_response():
    return jsonify({"error": "Credenciais inválidas"}), HTTPStatus.UNAUTHORIZED


@bp.post("")
def register():
    payload = _parse_json()
    email = (payload.get("email") or "").strip()
    password = payload.get("password") or ""

    if not email or not password:
        return _missing_credentials_response()

    if User.query.filter_by(email=email).first():
        return _conflict_response()

    user = create_user(email, password)
    return jsonify({"id": user.id, "email": user.email}), HTTPStatus.CREATED


@bp.post("/login")
def login():
    payload = _parse_json()
    email = (payload.get("email") or "").strip()
    password = payload.get("password") or ""

    if not email or not password:
        return _missing_credentials_response()

    token = authenticate(email, password)
    if not token:
        return _invalid_credentials_response()

    return jsonify({"access_token": token}), HTTPStatus.OK


@bp.get("")
@jwt_required()
def list_users():
    _current_user_id = get_jwt_identity()
    users = User.query.with_entities(User.id, User.email).all()
    return (
        jsonify([
            {"id": user.id, "email": user.email}
            for user in users
        ]),
        HTTPStatus.OK,
    )
