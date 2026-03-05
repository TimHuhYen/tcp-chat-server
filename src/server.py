import socket
import threading

HOST = "0.0.0.0"
PORT = 5555

# IPv4 and TCP sock
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()

print(f"Server listening on port {HOST}:{PORT}")

def handle_client(conn, addr):
    print(f"Client connected: {addr}")

    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break

            print(f"{addr}: {data.decode()}")

        except:
            break

    print(f"Client disconnected: {addr}")
    conn.close()



while True:
    conn, addr = server.accept()

    thread = threading.Thread(target=handle_client, args=(conn, addr))
    thread.start()