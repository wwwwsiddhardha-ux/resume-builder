from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.database import db
from app.models import Task, User
from datetime import datetime

bp = Blueprint("task_api", __name__, url_prefix="/api/tasks")

@bp.route("/", methods=["POST"])
@jwt_required()
def create_task():
    user_id = get_jwt_identity()
    data = request.get_json() or {}
    title = data.get("title")
    if not title:
        return jsonify({"msg": "title required"}), 400
    t = Task(title=title, description=data.get("description"), status=data.get("status", "pending"))
    due = data.get("due_date")
    if due:
        try:
            t.due_date = datetime.fromisoformat(due)
        except Exception:
            pass
    t.user_id = user_id
    db.session.add(t)
    db.session.commit()
    return jsonify({"id": t.id, "title": t.title}), 201

@bp.route("/", methods=["GET"])
@jwt_required()
def list_tasks():
    user_id = get_jwt_identity()
    tasks = Task.query.filter_by(user_id=user_id).order_by(Task.created_at.desc()).all()
    out = []
    for t in tasks:
        out.append({"id": t.id, "title": t.title, "description": t.description, "status": t.status, "due_date": t.due_date.isoformat() if t.due_date else None})
    return jsonify(out)

@bp.route("/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):
    user_id = get_jwt_identity()
    t = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not t:
        return jsonify({"msg": "not found"}), 404
    data = request.get_json() or {}
    t.title = data.get("title", t.title)
    t.description = data.get("description", t.description)
    t.status = data.get("status", t.status)
    due = data.get("due_date")
    if due:
        try:
            t.due_date = datetime.fromisoformat(due)
        except Exception:
            pass
    db.session.commit()
    return jsonify({"msg": "updated"})

@bp.route("/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):
    user_id = get_jwt_identity()
    t = Task.query.filter_by(id=task_id, user_id=user_id).first()
    if not t:
        return jsonify({"msg": "not found"}), 404
    db.session.delete(t)
    db.session.commit()
    return jsonify({"msg": "deleted"})
