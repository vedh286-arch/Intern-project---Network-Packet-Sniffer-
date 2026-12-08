from scapy.all import sniff, IP, TCP, UDP
import sqlite3
from collections import defaultdict
from datetime import datetime


INTERFACE = r"\Device\NPF_{2200B630-84E7-4242-8058-48ED15F2DB1B}"

DATABASE = "packets.db"
LOG_FILE = "alerts.log"

PORT_SCAN_THRESHOLD = 10
FLOOD_THRESHOLD = 50

port_tracker = defaultdict(set)
packet_counter = defaultdict(int)


def log_alert(alert_type, source_ip, details):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = (
        f"[{timestamp}] [ALERT] {alert_type} | "
        f"Source IP: {source_ip} | {details}\n"
    )

    with open(LOG_FILE, "a") as file:
        file.write(message)

    print(message.strip())


def process_packet(packet):
    if IP not in packet:
        return

    source_ip = packet[IP].src
    destination_ip = packet[IP].dst
    packet_length = len(packet)

    source_port = None
    destination_port = None
    tcp_flags = None

    if TCP in packet:
        protocol = "TCP"
        source_port = packet[TCP].sport
        destination_port = packet[TCP].dport
        tcp_flags = str(packet[TCP].flags)

    elif UDP in packet:
        protocol = "UDP"
        source_port = packet[UDP].sport
        destination_port = packet[UDP].dport

    else:
        protocol = str(packet[IP].proto)

    # Store packet in SQLite
    cursor.execute("""
        INSERT INTO packets (
            source_ip,
            destination_ip,
            protocol,
            source_port,
            destination_port,
            packet_length,
            tcp_flags
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        source_ip,
        destination_ip,
        protocol,
        source_port,
        destination_port,
        packet_length,
        tcp_flags
    ))

    conn.commit()

    print(
        f"{source_ip} -> {destination_ip} | "
        f"{protocol} | "
        f"{source_port} -> {destination_port} | "
        f"{packet_length} bytes"
    )

    # Track packets for flood detection
    packet_counter[source_ip] += 1

    if packet_counter[source_ip] == FLOOD_THRESHOLD:
        log_alert(
            "Possible Traffic Flood",
            source_ip,
            f"Packet Count: {packet_counter[source_ip]}"
        )

    # Track unique destination ports for port-scan detection
    if destination_port is not None:
        port_tracker[source_ip].add(destination_port)

        if len(port_tracker[source_ip]) == PORT_SCAN_THRESHOLD:
            log_alert(
                "Possible Port Scan",
                source_ip,
                f"Unique Ports: {len(port_tracker[source_ip])} | "
                f"Ports: {sorted(port_tracker[source_ip])}"
            )


# Create database connection
conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS packets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_ip TEXT,
    destination_ip TEXT,
    protocol TEXT,
    source_port INTEGER,
    destination_port INTEGER,
    packet_length INTEGER,
    tcp_flags TEXT
)
""")

conn.commit()


print("===================================")
print(" Network Packet Sniffer Started")
print("===================================")
print("Interface: Wi-Fi")
print("Capturing packets for 10 seconds...\n")


packets = sniff(
    iface=INTERFACE,
    timeout=10,
    prn=process_packet
)


conn.close()

print("\n===================================")
print(f"Capture complete. Total packets: {len(packets)}")
print("Packet data saved to packets.db")
print("===================================")