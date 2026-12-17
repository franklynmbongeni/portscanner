import socket
import argparse

parser = argparse.ArgumentParser(description="Simple TCP port scanner")
parser.add_argument("Target", help="IP address or hostname to scan")
parser.add_argument("-s", "--start", type = int , default=1, help="first port (Default 1)")
parser.add_argument("-e", "--end", type=int, default=1024, help="last port (default 1024)")
parser.add_argument("-t", "--timeout", type=float, default=0.5, help="Seconds to wait per port")
args = parser.parse_args()

try:
    target_ip = socket.gethostbyname(args.Target)
except socket.gaierror:
    print(f"Could not resolve hostname: {args.target}")
    exit(1)

print(f"Scanning {args.Target} ({target_ip} from port {args.start} to {args.end}...")

open_ports = []

for port in range(args.start, args.end + 1):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(args.timeout)

    if sock.connect_ex((target_ip, port)) == 0:
        print(f"Port {port} is Open")
        open_ports.append(port)
    sock.close()

print(f"Done. Open ports: {open_ports}")