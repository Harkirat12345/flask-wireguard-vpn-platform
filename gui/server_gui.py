import os
import sys

sys.path.insert(
    0,
    os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
)

from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QPushButton,
    QWidget,
)

from firebase_admin import firestore
from app import create_app


create_app()


class ServerGUI(QMainWindow):
    def __init__(self):
        super().__init__()

        self.db = firestore.client()

        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Cybertection VPN Admin Dashboard")
        self.setGeometry(100, 100, 900, 600)

        layout = QVBoxLayout()

        self.table = QTableWidget()
        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels([
            "User",
            "Device",
            "IP",
            "Status",
            "Connected"
        ])

        layout.addWidget(self.table)

        refresh_btn = QPushButton("Refresh Sessions")
        refresh_btn.clicked.connect(self.load_sessions)

        layout.addWidget(refresh_btn)

        container = QWidget()
        container.setLayout(layout)

        self.setCentralWidget(container)

        self.load_sessions()

    def load_sessions(self):
        self.table.setRowCount(0)

        sessions = (
            self.db.collection("vpn_sessions")
            .where("status", "==", "active")
            .stream()
        )

        for row, session in enumerate(sessions):
            data = session.to_dict()

            self.table.insertRow(row)

            self.table.setItem(
                row,
                0,
                QTableWidgetItem(str(data.get("userId", "")))
            )

            self.table.setItem(
                row,
                1,
                QTableWidgetItem(str(data.get("deviceId", "")))
            )

            self.table.setItem(
                row,
                2,
                QTableWidgetItem(str(data.get("client_ip", "")))
            )

            self.table.setItem(
                row,
                3,
                QTableWidgetItem(str(data.get("status", "")))
            )

            self.table.setItem(
                row,
                4,
                QTableWidgetItem(str(data.get("connected_at", "")))
            )


if __name__ == "__main__":
    qt_app = QApplication(sys.argv)

    window = ServerGUI()
    window.show()

    sys.exit(qt_app.exec_())

