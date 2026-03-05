import socket

HOST = "127.0.0.1"
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, PORT))

print("Connected to server")

while True:
    msg = input("Send message: ")

    if msg.lower() == "quit":
        break

    client.send(msg.encode())

client.close()
print("Connection closed")