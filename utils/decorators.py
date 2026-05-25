from functools import wraps
from flask import request, jsonify
from firebase_admin import auth

def require_auth(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        h = request.headers.get("Authorization", "")

        if not h.startswith("Bearer "):
            return jsonify({"error": "Missing token"}), 401

        try:
            decoded = auth.verify_id_token(h.split(" ", 1)[1])
            request.user_id = decoded["uid"]
        except Exception:
            return jsonify({"error": "Invalid token"}), 401

        return f(*args, **kwargs)

    return decorated

