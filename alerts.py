from datetime import datetime


LOG_FILE = "alerts.log"


def log_alert(alert_type, source_ip, details):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = (
        f"[{timestamp}] "
        f"[ALERT] {alert_type} | "
        f"Source IP: {source_ip} | "
        f"{details}\n"
    )

    with open(LOG_FILE, "a") as file:
        file.write(message)

    print(message.strip())


if __name__ == "__main__":
    log_alert(
        "TEST ALERT",
        "192.168.1.100",
        "Alert logging system test"
    )