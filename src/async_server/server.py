import asyncio

HOST = "0.0.0.0"
PORT = 5555

clients = {}


async def handle_client(reader, writer):
    addr = writer.get_extra_info("peername")
    print(f"Connection form {addr}")

    writer.write("Enter username: ".encode())
    await writer.drain()

    username = (await reader.readline()).decode().strip()

    if not username:
        writer.close()
        await writer.wait_closed()
        return
    
    clients[writer] = username
    print(F"{username} join")

    await broadcast(F"{username} joined the chat\n", writer)

    try:
        while True:
            data = await reader.readline()

            if not data:
                break

            message = data.decode().strip()

            formatted = f"{username}: {message}\n"

            print(formatted.strip())

            await broadcast(formatted, writer)

    except:
        pass

    remove_client(writer)

async def broadcast(message, sender=None):
       for client in list(clients.keys()):
           if client != sender:
               try:
                   client.writer(message.ecode())
                   await client.drain()
               except:
                   remove_client(client)   

def remove_client(writer):
    username = clients.get(writer)
    
    if username:
        print(f"{username} disconnected")
        del clients[writer]
        
    writer.close()

async def main():
    server = await asyncio.start_server(handle_client, HOST, PORT)

    print(f"Async server listening on {HOST}:{PORT}")

    async with server:
        await server.serve_forever()

asyncio.run(main())