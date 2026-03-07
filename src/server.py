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

clients_lock = threading.Lock()
clients = {} # socket : username

def broadcast(message, sender=None):
    with clients_lock:
        for client in clients:
            if client != sender:
                try:
                    client.send(message)
                except:
                    pass


def remove_client(conn):
    with clients_lock:
        username = clients.get(conn)

        if username:
            del clients[conn]

    if username:
        print(f"{username} disconnected")
        broadcast(F"{username} left the chat\n".encode())

    conn.close()


def handle_client(conn, addr):
    try:
        conn.send("Enter username: ".encode())
        username = conn.recv(1024).decode().strip()

        if not username:
            conn.close()
            return
        
        with clients_lock:
            clients[conn] = username

        print(f"{username} connected from {addr}")

        broadcast(F"{username} joined the chat\n".encode())\
        
        while True:
            message = conn.recv(1024)

            if not message:
                break

            formatted = f"{username}: {message.decode()}".encode()
            print(formatted, conn)

            broadcast(formatted, conn)
        
    except Exception as e:
        print(F"Error with {addr}: {e}")

    remove_client(conn)


while True:
    conn, addr = server.accept()
    
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()