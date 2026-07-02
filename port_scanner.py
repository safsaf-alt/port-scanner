import socket
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

def scan_port(target, port):
    """Tries to connect to a single port. Returns (port, True/False)."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((target, port))
    sock.close()
    return port, result == 0


def scan_range(target, start_port, end_port, max_threads=100):
    print(f"\nScanning {target} from port {start_port} to {end_port}...")
    print(f"Started at: {datetime.now().strftime('%H:%M:%S')}\n")

    open_ports = []

    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        # Submit all port checks at once — they run concurrently
        futures = [executor.submit(scan_port, target, port)
                   for port in range(start_port, end_port + 1)]

        # As each one finishes (in whatever order), check the result
        for future in as_completed(futures):
            port, is_open = future.result()
            if is_open:
                print(f"✅ Port {port} is OPEN")
                open_ports.append(port)

    open_ports.sort()
    print(f"\nScan finished at {datetime.now().strftime('%H:%M:%S')}")
    print(f"Found {len(open_ports)} open port(s): {open_ports}")


if __name__ == "__main__":
    target = input("Enter target (use 'localhost' for your own machine): ").strip()
    start_port = int(input("Start port (e.g. 1): "))
    end_port = int(input("End port (e.g. 1024): "))

    scan_range(target, start_port, end_port)