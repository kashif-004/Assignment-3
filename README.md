
# Assignment 03
## Software Construction and Development
**COMSATS University Islamabad, Attock Campus**

This repository contains the implementation of Assignment 03, including CampusEats and LibSeat applications.

## 1. Requirements

The following software is required:

- Python 3.10 or later
- FastAPI
- Uvicorn
- Locust

## 2. Installation

First, download or clone this repository.

Open the project folder in VS Code.

Open the terminal and execute:

```bash
python -m venv venv
```

Activate the virtual environment.

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

Install the required libraries:

```bash
pip install fastapi uvicorn locust
```

## 3. Question 3 - LibSeat Booking System

This question compares two booking endpoints.

- V1: Booking confirmation happens inside the request.
- V2: Booking confirmation is processed using a background queue and worker thread.

### Step 1: Run the FastAPI application

Open the terminal inside the q3 folder.

Execute:

```bash
uvicorn q3_app:app --reload
```

The application will run at:

http://127.0.0.1:8000

### Step 2: Test V1 - Synchronous Booking

Open another terminal inside the q3 folder.

Run:

```powershell
$env:ENDPOINT="/v1/bookings"
locust -f locustfile_q3.py --host http://127.0.0.1:8000
```

Open the Locust interface:

http://localhost:8089

Enter the following settings:

- Number of users: 100
- Spawn rate: 10 users per second
- Run time: 2 minutes

Start the test and record the results.

Repeat the test with 200 users.

### Step 3: Test V2 - Queued Booking

Stop the previous Locust test.

In PowerShell, execute:

```powershell
$env:ENDPOINT="/v2/bookings"
locust -f locustfile_q3.py --host http://127.0.0.1:8000
```

Repeat the tests with:

- 100 users
- 200 users

Keep the spawn rate and test duration unchanged.

Record the p95 response time, requests and failures.

## 4. Question 4 - CampusEats Order Status

This question compares polling and Server-Sent Events (SSE).

### Step 1: Run the FastAPI application

Open the terminal inside the q4 folder.

Execute:

```bash
uvicorn q4_app:app --reload
```

The application will run at:

http://127.0.0.1:8000

### Step 2: Test Polling

Open another terminal inside the q4 folder.

Execute:

```powershell
$env:MODE="poll"
locust -f locustfile_q4.py --host http://127.0.0.1:8000
```

Open:

http://localhost:8089

Perform the following tests:

- 50 users
- 100 users
- 200 users

Use a spawn rate of 10 users per second and a duration of 2 minutes for each run.

### Step 3: Test Server-Sent Events (SSE)

Execute:

```powershell
$env:MODE="sse"
locust -f locustfile_q4.py --host http://127.0.0.1:8000
```

Repeat the tests with:

- 50 users
- 100 users
- 200 users

Keep the test conditions unchanged.

Record the requests, failures, response times and status update delays.

## 5. Testing and Results

For every test, record:

- Number of simulated users
- Number of requests handled
- 95th percentile response time (p95)
- Number of failed requests
- Status update delay (Question 4)

Take screenshots of the Locust Statistics page after each test.

Save the screenshots in the evidence folder.

## 6. Project Structure

```text
Assignment-03/
│
├── README.md
│
├── q3/
│   ├── q3_app.py
│   └── locustfile_q3.py
│
├── q4/
│   ├── q4_app.py
│   └── locustfile_q4.py
│
└── evidence/
    ├── q3-v1-100.png
    ├── q3-v1-200.png
    ├── q3-v2-100.png
    ├── q3-v2-200.png
    ├── q4-poll-50.png
    ├── q4-poll-100.png
    ├── q4-poll-200.png
    ├── q4-sse-50.png
    ├── q4-sse-100.png
    └── q4-sse-200.png
```

## 7. Limitations

- The Q3 queue is an in-memory queue and is not durable.
- The queued endpoint returns a received response before final confirmation.
- The Q4 application uses simulated order statuses.
- SSE status delay must be measured from the actual status change to event receipt.
- Actual performance results depend on the computer and testing environment.

## 8. Conclusion

The project demonstrates AI-driven software design, code generation, architecture comparison, and performance testing using FastAPI and Locust.

The two booking approaches and two order-status approaches can be compared using the recorded test results.
