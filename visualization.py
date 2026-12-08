import sqlite3
import matplotlib.pyplot as plt


DATABASE = "packets.db"


def load_packet_data():
    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""
        SELECT protocol, COUNT(*)
        FROM packets
        GROUP BY protocol
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def create_protocol_chart(data):
    protocols = [row[0] for row in data]
    counts = [row[1] for row in data]

    plt.figure(figsize=(8, 5))

    plt.bar(protocols, counts)

    plt.title("Network Traffic by Protocol")
    plt.xlabel("Protocol")
    plt.ylabel("Packet Count")

    plt.tight_layout()

    plt.savefig("traffic_summary.png")

    plt.show()


if __name__ == "__main__":
    print("Loading packet data...")

    data = load_packet_data()

    if data:
        print("\n=== Traffic Summary ===")

        for protocol, count in data:
            print(f"{protocol}: {count} packets")

        create_protocol_chart(data)

        print("\nTraffic chart saved as traffic_summary.png")
    else:
        print("No packet data found.")