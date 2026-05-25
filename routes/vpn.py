from flask import Blueprint, request, jsonify
from firebase_admin import firestore
from utils.decorators import require_auth
from utils.wireguard import WireGuardManager
from config import Config

vpn_bp = Blueprint("vpn", __name__, url_prefix="/api/vpn")

wg = WireGuardManager()

@vpn_bp.route("/connect", methods=["POST"])
@require_auth
def connect():
    db = firestore.client()

    user = db.collection("users").document(
        request.user_id
    ).get().to_dict()

    if user["devices_connected"] >= user["max_devices"]:
        return jsonify({"error": "device limit"}), 403

    keys = wg.generate_keypair()

    client_ip = f"{Config.VPN_SUBNET_BASE}.100"

    wg.add_peer(keys["public_key"], client_ip)

    session = db.collection("vpn_sessions").document()

    session.set({
        "userId": request.user_id,
        "status": "active",
        "client_ip": client_ip,
        "client_public_key": keys["public_key"],
        "connected_at": firestore.SERVER_TIMESTAMP
    })

    return jsonify({
        "session_id": session.id,
        "client_private_key": keys["private_key"],
        "client_address": f"{client_ip}/32",
        "server_public_key": Config.WG_SERVER_PUBLIC_KEY,
        "server_endpoint": Config.WG_SERVER_ENDPOINT
    }), 200

