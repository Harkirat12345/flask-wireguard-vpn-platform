import subprocess

class WireGuardManager:
    def __init__(self, interface="wg0"):
        self.interface = interface

    def generate_keypair(self):
        priv = subprocess.check_output(
            ["wg", "genkey"]
        ).decode().strip()

        pub = subprocess.check_output(
            ["wg", "pubkey"],
            input=priv.encode()
        ).decode().strip()

        return {
            "private_key": priv,
            "public_key": pub
        }

    def add_peer(self, public_key, allowed_ip):
        subprocess.run([
            "sudo", "wg", "set", self.interface,
            "peer", public_key,
            "allowed-ips", f"{allowed_ip}/32"
        ], check=True)

    def remove_peer(self, public_key):
        subprocess.run([
            "sudo", "wg", "set", self.interface,
            "peer", public_key,
            "remove"
        ], check=True)

