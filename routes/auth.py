from flask import Blueprint, request, jsonify
from firebase_admin import auth, firestore

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

@auth_bp.route("/signup", methods=["POST"])
def signup():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "email and password required"}), 400

    try:
        user = auth.create_user(email=email, password=password)
    except auth.EmailAlreadyExistsError:
        return jsonify({"error": "email already registered"}), 409

    firestore.client().collection("users").document(user.uid).set({
        "email": email,
        "tier": "free",
        "devices_connected": 0,
        "max_devices": 1,
        "created_at": firestore.SERVER_TIMESTAMP
    })

    return jsonify({"uid": user.uid, "email": email}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    return jsonify({
        "message": "Use Firebase client login to get ID token"
    }), 200

