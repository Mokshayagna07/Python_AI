# JSON is a text format used by APIs, config files, and AI responses.
# In Python, JSON objects map closely to dictionaries and lists.
# dumps/loads convert between JSON text and Python values in memory.
# dump/load read and write JSON using a file.
# FastAPI and AI clients send and receive JSON all the time.

import json

# ------------------------------------------------------------
# 1. JSON vs Python dict + dumps() / loads()
# ------------------------------------------------------------
# Python dict uses True/None; JSON text uses true/null
# dumps(): Python value -> JSON string
# loads(): JSON string -> Python value

api_response = {
    "model": "mini-llm",
    "success": True,
    "tokens_used": 42,
    "error": None,
}

json_text = json.dumps(api_response)  # convert dict to JSON text
print(json_text)
# Expected output:
# {"model": "mini-llm", "success": true, "tokens_used": 42, "error": null}

parsed = json.loads(json_text)  # convert JSON text back to dict
print(parsed["model"])
print(parsed["success"])
# Expected output:
# mini-llm
# True


# ------------------------------------------------------------
# 2. dump() / load() with a file
# ------------------------------------------------------------
# dump(): write JSON into a file
# load(): read JSON from a file into Python

model_output = {
    "prompt": "Summarize student feedback",
    "answer": "Students liked the new lab.",
    "score": 0.93,
}

json_file = "sample_model_output.json"

with open(json_file, "w") as file:
    json.dump(model_output, file, indent=2)  # indent makes the file readable

with open(json_file, "r") as file:
    loaded_output = json.load(file)

print(loaded_output["answer"])
print(loaded_output["score"])
# Expected output:
# Students liked the new lab.
# 0.93


# ------------------------------------------------------------
# 3. Practical API / AI example
# ------------------------------------------------------------
# An AI client often builds a request dict, sends JSON, then reads JSON back.

request_body = {
    "user_id": "U101",
    "message": "Explain context managers",
}

request_json = json.dumps(request_body)
print("Request JSON:", request_json)
# Expected output:
# Request JSON: {"user_id": "U101", "message": "Explain context managers"}

# Pretend this text came back from an API
response_json = '{"reply": "A context manager cleans up resources.", "status": "ok"}'
response_data = json.loads(response_json)
print("AI reply:", response_data["reply"])
# Expected output:
# AI reply: A context manager cleans up resources.
