from firebase_admin import firestore

def get_user(uid):
    doc = firestore.client().collection("users").document(uid).get()
    return doc.to_dict() if doc.exists else None

def create_vpn_session(user_id, device_id, client_ip, public_key):
    ref = firestore.client().collection("vpn_sessions").document()
    ref.set({
        "userId": user_id,
        "deviceId": device_id,
        "status": "active",
        "client_ip": client_ip,
        "client_public_key": public_key,
        "connected_at": firestore.SERVER_TIMESTAMP
    })
    return ref.id

