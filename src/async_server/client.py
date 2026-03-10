import sys
import asyncio

HOST = "127.0.0.1"
PORT = 5555

async def receive(reader):
    while True:
        data = await reader.readline()
        if not data:
            print("Disconnected from server")
            break    
        print(data.decode().strip())


async def send(writer):
    loop = asyncio.get_event_loop()

    while True:
        message = await loop.run_in_executor(None, sys.stdin.readline)

        if not message:
                continue

        writer.write(message.encode())
        await writer.drain()


async def main():
    reader, writer = await asyncio.open_connection(HOST, PORT)

    # run, rec, and send at same time
    await asyncio.gather(
         receive(reader),
         send(writer)
    )


asyncio.run(main())