import sys
import asyncio

HOST = "127.0.0.1"
PORT = 5555

async def receive(reader):
    while True:
        data = await reader.readline()
        if not data:
            break    
        print(data.decode().strip())

async def send(writer):
    loop = asyncio.get_event_loop()

    while True:
        message = await loop.run_in_executor(None, sys.stdin.readline)
        writer.write(message.encode())
        await writer.drain()

async def main():
    reader, writer = await asyncio.open_connection(HOST, PORT)

    asyncio.create_task(receive(reader))

    await send(writer)

asyncio.run(main())