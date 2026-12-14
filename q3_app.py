
from fastapi import FastAPI
from queue import Queue, Empty
from threading import Thread, Event
from time import sleep
from uuid import uuid4

app = FastAPI()

jobs = Queue()
stop = Event()

def worker():
    while not stop.is_set():
        try:
            job = jobs.get(timeout=0.2)
        except Empty:
            continue

        sleep(0.3)
        print("Booking confirmed:", job)
        jobs.task_done()

@app.on_event("startup")
def start_worker():
    stop.clear()
    Thread(target=worker, daemon=True).start()

@app.on_event("shutdown")
def stop_worker():
    stop.set()

@app.post("/v1/bookings")
def sync_booking():
    booking_id = str(uuid4())

    sleep(0.3)

    return {
        "status": "confirmed",
        "booking_id": booking_id
    }

@app.post("/v2/bookings")
def queued_booking():
    booking_id = str(uuid4())

    jobs.put(booking_id)

    return {
        "status": "received",
        "booking_id": booking_id
    }
