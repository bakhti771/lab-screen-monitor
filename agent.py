import json
import platform
import socket
from datetime import datetime, timezone


def collect_workstation_status() -> dict:
    """Collect basic workstation telemetry for lab monitoring."""
    hostname = socket.gethostname()
    try:
        ip_address = socket.gethostbyname(hostname)
    except socket.gaierror:
        ip_address = "127.0.0.1"

    return {
        "hostname": hostname,
        "ip_address": ip_address,
        "os": platform.system(),
        "os_release": platform.release(),
        "architecture": platform.machine(),
        "python_version": platform.python_version(),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "status": "online",
    }


def main():
    print("EduLab Monitor Agent started...")
    status = collect_workstation_status()
    print(json.dumps(status, indent=2))


if __name__ == "__main__":
    main()
