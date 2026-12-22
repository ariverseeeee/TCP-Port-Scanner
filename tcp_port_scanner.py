import socket
import ipaddress

print("=====TCP PORT SCANNER=====")
host = input("Enter target IP: ")

try:
    target_ip = ipaddress.ip_address(host)

except ValueError:
    print("Invalid IP address.")
    raise SystemExit

try:
    start_port = int(input("Enter starting port: "))
    end_port = int(input("Enter ending port: "))

except ValueError:
    print("Enter a valid integer")

if not (1 <= start_port <= end_port <= 65535):
    print("Invalid port range.")
    raise SystemExit

if end_port - start_port + 1 > 15:
    print("Please choose a range of 15 ports or fewer.")
    raise SystemExit

print(f"checking ports {start_port}-{end_port}...\n")

for port in range(start_port, end_port + 1):
    client_socket = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
        )
    
    client_socket.settimeout(3)
    
    try:
        result = client_socket.connect_ex((host, port))

        if result == 0:
            print(f"[OPEN] Port {port}")

    except socket.timeout:
        print(f"[TIMEOUT] Port {port}")

    except OSError:
        print(f"[ERROR] Port {port}")

    finally:
        client_socket.close()
