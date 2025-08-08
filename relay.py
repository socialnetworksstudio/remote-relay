import os, asyncio, websockets

PORT = int(os.getenv("PORT", "10000"))
TOKEN = os.getenv("RELAY_TOKEN", "dsfSDFBbr456dFGsdfsfdgdhdfg-2345sdfvSDFVS")

clients = {"agent": None, "controller": None}

async def handler(ws):
    # перше повідомлення має вигляд "<role> <token>"
    first = await ws.recv()
    try:
        role, token = first.strip().split(" ", 1)
    except Exception:
        await ws.close()
        return

    if token != TOKEN or role not in clients:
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
        if clients.get(role) is ws:
            clients[role] = None
        print(f"{role} disconnected")

async def main():
    async with websockets.serve(handler, "0.0.0.0", PORT):
        print(f"Relay on ws://0.0.0.0:{PORT}")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
