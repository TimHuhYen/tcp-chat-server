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

        broadcast(F"{username} joined the chat\n".encode())
        
        while True:
            message = conn.recv(1024)

            if not message:
                break

            msg = message.decode().strip()

            if msg.startswith("/w "):
                handle_whisper(conn, msg)
                continue

            formatted = f"{username}: {message.decode()}".encode()
            print(formatted.decode())

            broadcast(formatted, conn)
        
    except Exception as e:
        print(F"Error with {addr}: {e}")

    remove_client(conn)


def handle_whisper(sender_conn, msg):
    parts = msg.split(" ", 2)

    if len(parts) < 3:
        sender_conn.send("Usage: /w username message\n".encode())
        return
    
    target_username = parts[1]
    whisper_msg = parts[2]

    target_conn = None
    with clients_lock:
        for conn, username in clients.items():
            if username == target_username:
                target_conn = conn
                break

    if target_conn:
        sender_username = clients[sender_conn]

        target_conn.send(
            f"[WHISPER] {sender_username}: {whisper_msg}\n".encode()
        )

    else:
        sender_conn.send(
            f"User '{target_username}' not found\n".encode()
        )


while True:
    conn, addr = server.accept()
    
    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()