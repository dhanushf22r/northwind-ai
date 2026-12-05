# Concept 2: one real API call through OpenRouter, reading the token USAGE the provider returns.
# Setup: OPENROUTER_API_KEY=... in .env (repo root). Model names: see openrouter.ai/models
# PREDICT FIRST: roughly how many prompt tokens and completion tokens will this use?
import json, os, time, urllib.request

for line in open(".env"):
    if "=" in line and not line.startswith("#"):
        k, v = line.strip().split("=", 1); os.environ.setdefault(k, v)

MODEL = "openai/gpt-4o-mini"     # swap for any model on OpenRouter
body = {"model": MODEL, "temperature": 0,
        "messages": [{"role": "system", "content": "Reply with JSON only: {\"category\":..., \"urgency\":...}"},
                     {"role": "user", "content": "Box arrived crushed, TVs broken, need refund today"}]}
req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",
                             data=json.dumps(body).encode(),
                             headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"],
                                      "Content-Type": "application/json"})
start = time.time()
with urllib.request.urlopen(req) as r:
    data = json.loads(r.read())
print("reply  :", data["choices"][0]["message"]["content"])
print("usage  :", data["usage"])                 # prompt_tokens, completion_tokens, total_tokens
print(f"seconds: {time.time() - start:.2f}")

# CHANGE ONE THING: set temperature to 1.5 and run 3 times. Does the JSON stay identical?
