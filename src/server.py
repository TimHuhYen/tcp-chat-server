import socket
import threading

HOST = "0.0.0.0"
PORT = 5555

# IPv4 and TCP sock
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()

clients = {}

print(f"Server listening on port {HOST}:{PORT}")


def broadcast(message, sender):
    for client in clients:
        if client != sender:
            client.send(message)

def handle_client(conn, addr):

    username = clients[conn]

    while True:
        try:
            message = conn.recv(1024)

            if not message:
                break

            print(f"{username}: {message.decode()}")

            broadcast(f"{username}: {message.decode()}".encode(), conn)

        except:
            break

    print(f"{username} disconnected")

    del clients[conn]
    conn.close()

while True:
    conn, addr = server.accept()
    
    conn.send("Enter username: ".encode())

    username = conn.recv(1024).decode().strip()

    clients[conn] = username

    print(f"{username} connected from {addr}")

    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()