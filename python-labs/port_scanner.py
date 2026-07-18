import socket

target = input("IP o dominio: ")

print(f"\nEscaneando {target}...\n")

for port in range(1, 101):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"Puerto {port} abierto")

    sock.close()
