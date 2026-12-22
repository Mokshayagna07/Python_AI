# Async code lets one program wait on slow tasks without blocking everything.
# Use async when an API, database, or AI model call spends time waiting.
# `async def` creates a coroutine; `await` pauses until that work finishes.
# `asyncio.gather()` can run several waiting tasks at the same time.
# FastAPI endpoints often use async so the server can handle more requests.

import asyncio
import time


# ------------------------------------------------------------
# 1. Sync vs async basics
# ------------------------------------------------------------
# Sync: one call finishes before the next starts
# Async: while one call waits, another can run

def sync_ai_call(name, seconds):
    time.sleep(seconds)  # pretend a model is working
    return name + " done"


async def async_ai_call(name, seconds):
    await asyncio.sleep(seconds)  # wait without blocking other tasks
    return name + " done"


print("Sync start")
print(sync_ai_call("summary", 0.2))
print(sync_ai_call("translate", 0.2))
print("Sync finished")
# Expected output:
# Sync start
# summary done
# translate done
# Sync finished
# (sync runs one after another)


# ------------------------------------------------------------
# 2. async def, await, and asyncio.run()
# ------------------------------------------------------------
# asyncio.run() starts the event loop and runs one coroutine

async def fetch_model_status():
    print("Checking model...")
    await asyncio.sleep(0.2)  # pretend an API request is in flight
    return {"model": "mini-llm", "status": "ready"}


status = asyncio.run(fetch_model_status())
print(status)
# Expected output:
# Checking model...
# {'model': 'mini-llm', 'status': 'ready'}


# ------------------------------------------------------------
# 3. asyncio.gather(): multiple API/AI operations together
# ------------------------------------------------------------
# gather waits for all given coroutines and returns a list of results

async def call_api(endpoint):
    await asyncio.sleep(0.3)  # pretend network delay
    return "OK from " + endpoint


async def run_many_calls():
    results = await asyncio.gather(
        call_api("/users"),
        call_api("/products"),
        call_api("/predict"),
    )
    return results


print(asyncio.run(run_many_calls()))
# Expected output:
# ['OK from /users', 'OK from /products', 'OK from /predict']
# (these three waits overlap, so total time is closer to 0.3s than 0.9s)
