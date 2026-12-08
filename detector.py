import sqlite3
from collections import defaultdict
from datetime import datetime

DATABASE = "packets.db"
PORT_SCAN_THRESHOLD = 10
LOG_FILE = "alerts.log"


def log_alert(source_ip, ports):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = (
        f"[{timestamp}] [ALERT] Possible Port Scan | "
        f"Source IP: {source_ip} | "
        f"Unique Ports: {len(ports)} | "
        f"Ports: {sorted(ports)}\n"
    )

    with open(LOG_FILE, "a") as file:
        file.write(message)

    print(message.strip())


def detect_port_scan():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT source_ip, destination_port
        FROM packets
        WHERE destination_port IS NOT NULL
    """)

    rows = cursor.fetchall()
    conn.close()

    ports_by_source = defaultdict(set)

    for source_ip, destination_port in rows:
        ports_by_source[source_ip].add(destination_port)

    print("\n=== Port Scan Detection ===")

    detected = False

    for source_ip, ports in ports_by_source.items():

        if len(ports) >= PORT_SCAN_THRESHOLD:
            print("[ALERT] Possible port scan detected!")
            print(f"Source IP       : {source_ip}")
            print(f"Unique ports    : {len(ports)}")
            print(f"Ports contacted : {sorted(ports)}")

            log_alert(source_ip, ports)

            detected = True

    if not detected:
        print("No possible port scan detected.")

    print("===========================\n")


if __name__ == "__main__":
    detect_port_scan()