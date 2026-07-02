import socket
from datetime import datetime

def scan_port(target, port):
    """Tries to connect to a single port. Returns True if open."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)  # don't wait forever on closed ports
    result = sock.connect_ex((target, port))
    sock.close()
    return result == 0  # 0 means the connection succeeded = port is open


def scan_range(target, start_port, end_port):
    print(f"\nScanning {target} from port {start_port} to {end_port}...")
    print(f"Started at: {datetime.now().strftime('%H:%M:%S')}\n")

    open_ports = []
    for port in range(start_port, end_port + 1):
        if scan_port(target, port):
            print(f"✅ Port {port} is OPEN")
            open_ports.append(port)

    print(f"\nScan finished. Found {len(open_ports)} open port(s): {open_ports}")


if __name__ == "__main__":
    target = input("Enter target (use 'localhost' for your own machine): ").strip()
    start_port = int(input("Start port (e.g. 1): "))
    end_port = int(input("End port (e.g. 1024): "))

    scan_range(target, start_port, end_port)