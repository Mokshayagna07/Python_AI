# HTTP requests let your program talk to web APIs.
# GET reads data; POST sends data to create or run something.
# Query parameters filter results; a JSON body carries structured input.
# Status codes such as 200 or 404 tell you if the call succeeded.
# FastAPI and AI apps often use `httpx` for async calls; `requests` is simpler for sync code.

import requests

# Public demo API used for learning. Needs an internet connection.
BASE_URL = "https://jsonplaceholder.typicode.com"

# ------------------------------------------------------------
# 1. GET with request parameters
# ------------------------------------------------------------
# params= adds ?userId=1 to the URL
# status_code 200 usually means success

try:
    response = requests.get(
        BASE_URL + "/posts",
        params={"userId": 1},  # filter posts for user 1
        timeout=10,
    )
    print("GET status:", response.status_code)

    if response.status_code == 200:
        posts = response.json()  # convert JSON response into a Python list
        print("First post title:", posts[0]["title"])
    else:
        print("GET failed")
except requests.RequestException as error:
    print("GET request error:", error)
# Expected output (needs internet):
# GET status: 200
# First post title: <a sample title from the API>


# ------------------------------------------------------------
# 2. POST with a JSON request body
# ------------------------------------------------------------
# json= sends a Python dict as a JSON request body
# 201 often means a new record was created

payload = {
    "title": "AI prediction request",
    "body": "Summarize this student report",
    "userId": 1,
}

try:
    response = requests.post(
        BASE_URL + "/posts",
        json=payload,  # sets Content-Type to application/json
        timeout=10,
    )
    print("POST status:", response.status_code)
    created = response.json()
    print("Created id:", created.get("id"))
    print("Created title:", created.get("title"))
except requests.RequestException as error:
    print("POST request error:", error)
# Expected output (needs internet):
# POST status: 201
# Created id: 101
# Created title: AI prediction request


# ------------------------------------------------------------
# 3. Basic error handling with status codes
# ------------------------------------------------------------
# raise_for_status() raises an error for 4xx/5xx responses
# Useful before using response data in FastAPI or AI workflows

try:
    response = requests.get(BASE_URL + "/posts/999999", timeout=10)
    print("Missing resource status:", response.status_code)
    response.raise_for_status()  # 404 becomes an HTTPError
    print(response.json())
except requests.HTTPError as error:
    print("HTTP error:", error)
except requests.RequestException as error:
    print("Request error:", error)
# Expected output (needs internet):
# Missing resource status: 404
# HTTP error: 404 Client Error: Not Found for url: ...

# Note:
# `requests` is synchronous (waits for each call to finish).
# In async FastAPI projects, `httpx` is a common alternative:
#   async with httpx.AsyncClient() as client:
#       response = await client.get(url)
# Install if needed: pip install requests
