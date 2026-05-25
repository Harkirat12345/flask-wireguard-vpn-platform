from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
import firebase_admin
from firebase_admin import credentials

def create_app():
    if not firebase_admin._apps:
        cred = credentials.Certificate(Config.FIREBASE_KEY_PATH)
        firebase_admin.initialize_app(cred, {
            "projectId": Config.FIREBASE_PROJECT_ID
        })

    app = Flask(__name__)
    app.config.from_object(Config)
    CORS(app)

    from routes.auth import auth_bp
    from routes.vpn import vpn_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(vpn_bp)

    @app.route("/api/health")
    def health():
        return jsonify({"status": "ok"}), 200

    return app

if __name__ == "__main__":
    create_app().run(host="127.0.0.1", port=5000, debug=True)

