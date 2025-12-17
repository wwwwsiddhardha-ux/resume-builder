from flask import Flask, jsonify
from flask_jwt_extended import JWTManager
from app.config import Config
from app.database import init_db
from user_api import bp as user_bp
from task_api import bp as task_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    JWTManager(app)
    init_db(app)
    app.register_blueprint(user_bp)
    app.register_blueprint(task_bp)

    @app.route("/")
    def root():
        return jsonify({"message": "Resumate backend (Flask)"})

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000, debug=True)
