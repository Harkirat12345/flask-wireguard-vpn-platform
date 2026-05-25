import os
import sys
import requests

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QTextEdit,
    QWidget,
)


class ClientGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.api_url = "http://127.0.0.1:5000/api"
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Cybertection VPN Client")
        self.setGeometry(100, 100, 500, 650)

        layout = QVBoxLayout()

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)

        self.token_input = QTextEdit()
        self.token_input.setPlaceholderText("Paste Firebase ID Token here")

        self.status_label = QLabel("Status: Disconnected")

        self.config_text = QTextEdit()
        self.config_text.setReadOnly(True)

        btn_signup = QPushButton("Sign Up")
        btn_signup.clicked.connect(self.signup)

        btn_connect = QPushButton("Connect VPN")
        btn_connect.clicked.connect(self.connect_vpn)

        btn_disconnect = QPushButton("Disconnect")
        btn_disconnect.clicked.connect(self.disconnect_vpn)

        layout.addWidget(QLabel("Email:"))
        layout.addWidget(self.email_input)

        layout.addWidget(QLabel("Password:"))
        layout.addWidget(self.password_input)

        layout.addWidget(btn_signup)

        layout.addWidget(QLabel("Firebase ID Token:"))
        layout.addWidget(self.token_input)

        layout.addWidget(self.status_label)
        layout.addWidget(btn_connect)
        layout.addWidget(btn_disconnect)

        layout.addWidget(QLabel("VPN Config Output:"))
        layout.addWidget(self.config_text)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def signup(self):
        email = self.email_input.text().strip()
        password = self.password_input.text().strip()

        resp = requests.post(
            f"{self.api_url}/auth/signup",
            json={"email": email, "password": password}
        )

        if resp.status_code == 201:
            self.status_label.setText("Signup successful.")
        else:
            self.status_label.setText(f"Signup failed: {resp.text}")

    def connect_vpn(self):
        token = self.token_input.toPlainText().strip()

        if not token:
            self.status_label.setText("Paste Firebase ID token first.")
            return

        headers = {"Authorization": f"Bearer {token}"}

        resp = requests.post(
            f"{self.api_url}/vpn/connect",
            headers=headers
        )

        if resp.status_code != 200:
            self.status_label.setText("VPN connection failed.")
            self.config_text.setText(resp.text)
            return

        data = resp.json()

        config = f"""[Interface]
PrivateKey = {data["client_private_key"]}
Address = {data["client_address"]}
DNS = 1.1.1.1

[Peer]
PublicKey = {data["server_public_key"]}
Endpoint = {data["server_endpoint"]}
AllowedIPs = 0.0.0.0/0
PersistentKeepalive = 25
"""

        with open("client.conf", "w") as f:
            f.write(config)

        self.status_label.setText("VPN config generated and saved as client.conf.")
        self.config_text.setText(config)

    def disconnect_vpn(self):
        self.status_label.setText("Disconnected")
        self.config_text.clear()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ClientGUI()
    window.show()
    sys.exit(app.exec_())
