import socket

HOST = "0.0.0.0"
PORT = 5555

# IPv4 and TCP sock
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()

print(f"Server ilstening on port {PORT}")

conn, addr = server.accept()
print(f"Client connected from {addr}")

while True:
    data = conn.recv(1024)

    if not data:
        break

    print("Message from client:", data.decode())



conn.close()
server.close()