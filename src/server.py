import socket
import threading

HOST = "0.0.0.0"
PORT = 5555

# IPv4 and TCP sock
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()

clients = []

print(f"Server listening on port {HOST}:{PORT}")


def broadcast(message, sender):
    for client in clients:
        if client != sender:
            client.send(message)

def handle_client(conn, addr):
    print(f"{addr} connected")

    while True:
        try:
            message = conn.recv(1024)

            if not message:
                break

            print(f"{addr}: {message.decode()}")

            broadcast(message, conn)

        except:
            break

    print(f"{addr} disconnected")

    clients.remove(conn)
    conn.close()

while True:
    conn, addr = server.accept()

    clients.append(conn)

    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()