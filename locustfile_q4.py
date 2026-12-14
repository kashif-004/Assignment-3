
import os
from locust import HttpUser, task, between

MODE = os.getenv("MODE", "poll")

class StatusUser(HttpUser):

    wait_time = between(1, 2)

    @task
    def check_status(self):

        order = str(self.environment.runner.user_count % 50 + 1)

        if MODE == "sse":

            with self.client.get(
                f"/stream?order_id={order}",
                stream=True,
                timeout=10,
                catch_response=True
            ) as response:

                if response.status_code != 200:
                    response.failure("SSE failed")
                else:
                    response.success()

        else:

            self.client.get(
                f"/status?order_id={order}"
            )
