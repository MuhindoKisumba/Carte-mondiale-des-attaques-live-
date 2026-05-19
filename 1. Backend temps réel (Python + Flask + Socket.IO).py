from flask import Flask
from flask_socketio import SocketIO
import random
import time
import threading

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

ATTACK_TYPES = [
    "Brute Force SSH",
    "SQL Injection",
    "VPN Suspicious",
    "TOR Access",
    "DB Intrusion"
]

COUNTRIES = [
    {"country":"USA","lat":37.0902,"lon":-95.7129},
    {"country":"Germany","lat":51.1657,"lon":10.4515},
    {"country":"China","lat":35.8617,"lon":104.1954},
    {"country":"Brazil","lat":-14.2350,"lon":-51.9253},
    {"country":"Russia","lat":61.5240,"lon":105.3188},
    {"country":"DR Congo","lat":-4.0383,"lon":21.7587}
]

def generate_attacks():
    while True:
        attack = random.choice(COUNTRIES)

        payload = {
            "country": attack["country"],
            "lat": attack["lat"],
            "lon": attack["lon"],
            "type": random.choice(ATTACK_TYPES),
            "risk": round(random.uniform(0.4, 1.0), 2)
        }

        socketio.emit("attack_event", payload)
        time.sleep(2)

@app.route("/")
def home():
    return "SOC Map Backend Running"

if __name__ == "__main__":
    threading.Thread(target=generate_attacks).start()
    socketio.run(app, host="0.0.0.0", port=5000)