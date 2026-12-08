import sqlite3
from collections import defaultdict
from datetime import datetime

DATABASE = "packets.db"
FLOOD_THRESHOLD = 50
LOG_FILE = "alerts.log"


def log_alert(source_ip, packet_count):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = (
        f"[{timestamp}] [ALERT] Possible Traffic Flood | "
        f"Source IP: {source_ip} | "
        f"Packet Count: {packet_count}\n"
    )

    with open(LOG_FILE, "a") as file:
        file.write(message)

    print(message.strip())


def detect_flood():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT source_ip
        FROM packets
    """)

    rows = cursor.fetchall()
    conn.close()

    packet_count = defaultdict(int)

    for (source_ip,) in rows:
        packet_count[source_ip] += 1

    print("\n=== Flood Detection ===")

    detected = False

    for source_ip, count in packet_count.items():

        if count >= FLOOD_THRESHOLD:
            print("[ALERT] Possible traffic flood detected!")
            print(f"Source IP    : {source_ip}")
            print(f"Packet count : {count}")

            log_alert(source_ip, count)

            detected = True

    if not detected:
        print("No possible traffic flood detected.")

    print("======================\n")


if __name__ == "__main__":
    detect_flood()