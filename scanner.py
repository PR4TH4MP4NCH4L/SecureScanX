import socket

def scan_target(target):
    print(f"\nScanning Target : {target}\n")
    ports = [21,22,80,443]

    for port in ports:
        sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        result = sock.connect_ex((target,port))

        if result == 0:
            print(f"Port {port} is OPEN")
        else:
            print(f"Port {port} is CLOSED")

        sock.close()