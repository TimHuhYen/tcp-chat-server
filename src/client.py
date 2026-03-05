import socket
import threading

HOST = input("Host: ")
PORT = int(input("Port: "))

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected to server")


def receive_messages():
    while True:
        try:
            message = client.recv(1024)

            if not message:
                break
            print(message.decode())

        except:
            break



thread = threading.Thread(target=receive_messages)
thread.start()



while True:
    msg = input()
 
    if msg.lower() == "quit":
        break

    client.send(msg.encode())

client.close()