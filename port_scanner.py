import socket

def scan_port(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((host, port))
    s.close()
    return result == 0

host = input("Enter host (e.g. 127.0.0.1): ")
ports = [22, 80, 443, 8000, 8080]

print(f"\nScanning {host}...")
for port in ports:
    status = "Open" if scan_port(host, port) else "Closed"
    print(f"Port {port}: {status}")
