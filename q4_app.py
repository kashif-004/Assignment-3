
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from threading import Thread
from time import sleep
import asyncio
import json

app = FastAPI()

states = ["received", "cooking", "ready"]

orders = {
    str(i): "received"
    for i in range(1, 51)
}

def simulator():

    step = 0

    while True:
        sleep(2)
        step += 1

        for key in orders:
            orders[key] = states[min(step // 3, 2)]

@app.on_event("startup")
def start():
    Thread(target=simulator, daemon=True).start()

@app.get("/status")
def status(order_id: str = "1"):

    return {
        "order_id": order_id,
        "status": orders.get(order_id, "unknown")
    }

@app.get("/stream")
async def stream(order_id: str = "1"):

    async def events():

        previous = None

        while True:

            current = orders.get(order_id, "unknown")

            if current != previous:

                data = json.dumps({
                    "order_id": order_id,
                    "status": current
                })

                yield f"data: {data}\n\n"

                previous = current

            await asyncio.sleep(0.2)

    return StreamingResponse(
        events(),
        media_type="text/event-stream"
    )
