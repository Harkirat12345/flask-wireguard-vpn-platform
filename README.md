# 🔐 Flask WireGuard VPN Platform

<div align="center">

Self hosted VPN platform built with **Flask**, **WireGuard**, **Firebase Authentication**, and **PyQt5**.

Dynamic VPN peer provisioning • Secure authentication • Encrypted tunnels • GUI management dashboards

</div>

---

# 🚀 Features

| Feature | Description |
|---|---|
| 🔑 Firebase Authentication | Secure user authentication and token validation |
| 🌐 Dynamic WireGuard Peers | Automatically provisions WireGuard VPN clients |
| ⚡ Flask REST API | Backend API for VPN management and automation |
| 🖥️ Client GUI | PyQt5 desktop VPN client interface |
| 📊 Admin Dashboard | Real time VPN session management dashboard |
| 🧠 Firestore Integration | Tracks VPN sessions and user data |
| 🛡️ Encrypted Tunneling | Secure WireGuard VPN tunnels |
| 🐧 Linux VPN Infrastructure | Built and deployed in a Linux environment |
| ⚙️ Gunicorn Deployment | Production style backend deployment |

---

# 🛠️ Tech Stack

<div align="center">

| Backend | Security | Cloud | Deployment | GUI |
|---|---|---|---|---|
| Flask | WireGuard | Firebase | Gunicorn | PyQt5 |
| Python | VPN Tunneling | Firestore | Linux | Desktop App |

</div>

---

# 🧩 System Architecture

```text
┌──────────────────┐
│   Client GUI     │
└────────┬─────────┘
         ↓
┌──────────────────┐
│    Flask API     │
└────────┬─────────┘
         ↓
┌──────────────────┐
│ Firebase Auth    │
└────────┬─────────┘
         ↓
┌──────────────────┐
│ WireGuard Server │
└────────┬─────────┘
         ↓
┌──────────────────┐
│ Encrypted Tunnel │
└──────────────────┘
```

---

# 🧠 What This Project Demonstrates

<table>
<tr>
<td width="50%">

### 🔒 Security Engineering
- VPN infrastructure management
- Authentication workflows
- Encrypted tunneling
- WireGuard peer automation
- Session handling

</td>

<td width="50%">

### ⚙️ Backend Development
- Flask REST APIs
- Firestore integration
- Linux networking
- GUI development
- Production deployment

</td>
</tr>
</table>

---

# 📸 Screenshots

| Interface | Preview |
|---|---|
| 🖥️ VPN Client GUI | <img width="506" height="680" alt="Screenshot 2026-05-24 at 11 39 12 PM" src="https://github.com/user-attachments/assets/ec2e5d3a-9a23-48a0-857f-5a80858cfcb3" />
|
| 📊 Admin Dashboard | <img width="904" height="634" alt="Screenshot 2026-05-24 at 11 40 16 PM" src="https://github.com/user-attachments/assets/1b09958b-a55a-4935-aae1-29c0ad290f09" />
|
| 🌐 Active WireGuard Peers | <img width="630" height="327" alt="Screenshot 2026-05-24 at 11 41 26 PM" src="https://github.com/user-attachments/assets/e21c43d6-6171-4a29-bba8-cf13aa44d690" />
|

---

# ⚡ Example Active VPN Peer

```bash
sudo wg show
```

```text
peer: ...
allowed ips: 10.0.0.100/32
```

✔️ Proof of successful WireGuard VPN peer provisioning

---

# 🚀 Running The Project

## 1️⃣ Clone Repository

```bash
git clone https://github.com/Harkirat12345/flask-wireguard-vpn-platform.git
cd flask-wireguard-vpn-platform
```

---

## 2️⃣ Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Start Flask Development Server

```bash
python app.py
```

---

## 5️⃣ Start Gunicorn Production Server

```bash
gunicorn wsgi:application --config gunicorn_config.py
```

---

# 🔒 Security Notes

| Security Measure | Purpose |
|---|---|
| `.gitignore` Protection | Prevents secrets from being uploaded |
| Firebase Authentication | Validates users before VPN provisioning |
| WireGuard Encryption | Secure encrypted VPN tunnels |
| Firestore Session Tracking | Stores active VPN session metadata |

---

# 🌍 Future Improvements

- ☁️ VPS deployment for real public VPN routing
- 🌎 Multi region VPN endpoints
- 🐳 Docker containerization
- 📈 User analytics and monitoring
- 🌐 Web based management dashboard
- 🔄 Automatic VPN peer cleanup
- 🧭 Public IP masking and internet traffic routing

---

# 📌 Resume Summary

> Built a Flask + WireGuard VPN platform with Firebase authentication, dynamic peer provisioning, encrypted tunneling, Firestore session management, and PyQt5 management dashboards running in a Linux environment.

---

# ⚠️ Disclaimer

This project was created for educational, research, and cybersecurity learning purposes only.
