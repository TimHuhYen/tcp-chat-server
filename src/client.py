import socket

HOST = input("Host: ")
PORT = int(input("Port: "))

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

while True:
    msg = input("Message: ")

    if msg.lower() == "quit":
        break

    client.send(msg.encode())

client.close()