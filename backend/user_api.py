from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.database import db
from app.models import User

bp = Blueprint("user_api", __name__, url_prefix="/api/users")

@bp.route("/register", methods=["POST"]) 
def register():
    data = request.get_json() or {}
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    if not (username and email and password):
        return jsonify({"msg": "username, email and password required"}), 400
    if User.query.filter((User.username == username) | (User.email == email)).first():
        return jsonify({"msg": "user with that username or email already exists"}), 400
    u = User(username=username, email=email)
    u.set_password(password)
    db.session.add(u)
    db.session.commit()
    access = create_access_token(identity=u.id)
    return jsonify({"access_token": access, "user": {"id": u.id, "username": u.username, "email": u.email}}), 201

@bp.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    username = data.get("username")
    password = data.get("password")
    if not (username and password):
        return jsonify({"msg": "username and password required"}), 400
    user = User.query.filter((User.username == username) | (User.email == username)).first()
    if not user or not user.check_password(password):
        return jsonify({"msg": "invalid credentials"}), 401
    access = create_access_token(identity=user.id)
    return jsonify({"access_token": access, "user": {"id": user.id, "username": user.username, "email": user.email}})

@bp.route("/me", methods=["GET"]) 
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({"msg": "not found"}), 404
    return jsonify({"id": user.id, "username": user.username, "email": user.email, "full_name": user.full_name, "bio": user.bio})

@bp.route("/me", methods=["PUT"]) 
@jwt_required()
def update_profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({"msg": "not found"}), 404
    data = request.get_json() or {}
    user.full_name = data.get("full_name", user.full_name)
    user.bio = data.get("bio", user.bio)
    db.session.commit()
    return jsonify({"msg": "updated"})
