
import os
from locust import HttpUser, task, between

ENDPOINT = os.getenv("ENDPOINT", "/v1/bookings")

class BookingUser(HttpUser):

    wait_time = between(1, 3)

    @task
    def create_booking(self):

        with self.client.post(
            ENDPOINT,
            json={"seat_id": "A-12"},
            catch_response=True
        ) as response:

            if response.status_code != 200:
                response.failure("Booking failed")
