import asyncio
import websockets

clients = {"agent": None, "controller": None}

async def handler(ws):
    role = await ws.recv()
    if role not in clients:
        await ws.close()
        return
    clients[role] = ws
    print(f"{role} connected")

    try:
        async for msg in ws:
            if ws == clients["controller"] and clients["agent"]:
                await clients["agent"].send(msg)
            elif ws == clients["agent"] and clients["controller"]:
                await clients["controller"].send(msg)
    finally:
        clients[role] = None
        print(f"{role} disconnected")

async def main():
    async with websockets.serve(handler, "0.0.0.0", 10000):
        print("Relay running on ws://0.0.0.0:10000")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
