import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev")
    FIREBASE_PROJECT_ID = os.environ.get("FIREBASE_PROJECT_ID")
    FIREBASE_KEY_PATH = os.path.abspath("firebase-key.json")
    WG_INTERFACE = os.environ.get("WG_SERVER_INTERFACE", "wg0")
    WG_SERVER_PUBLIC_KEY = os.environ.get("WG_SERVER_PUBLIC_KEY")
    WG_SERVER_ENDPOINT = os.environ.get("WG_SERVER_ENDPOINT")
    VPN_SUBNET_BASE = os.environ.get("VPN_SUBNET", "10.0.0")

