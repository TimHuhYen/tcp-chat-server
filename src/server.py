import socket
import threading

HOST = "0.0.0.0"
PORT = 5555

# IPv4 and TCP sock
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen()


print(f"Server lisetning on {HOST}:{PORT}")

clients = {} # socket : username

def broadcast(message, sender=None):
    for client in clients:
        if client != sender:
            client.send(message)


def remove_client(conn):
    username = clients[conn]

    print(f"{username} disconnected")

    del clients[conn]

    broadcast(f"{username} left the chat\n".encode())

    conn.close()


def handle_client(conn, addr):
    username = clients[conn]

    while True:
        try:
            message = conn.recv(1024)

            if not message:
                break

            formatted = f"{username}: {message.decode()}".encode()
            print(formatted.decode())

            broadcast(f"{username}: {message.decode()}".encode(), conn)

        except:
            break

    remove_client(conn)


while True:
    conn, addr = server.accept()
    
    conn.send("Enter username: ".encode())

    username = conn.recv(1024).decode().strip()

    clients[conn] = username

    print(f"{username} connected from {addr}")

    broadcast(f"{username} joined the chat\n".encode())

    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()