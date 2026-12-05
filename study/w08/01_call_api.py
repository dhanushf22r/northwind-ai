# Call your API like the Vercel page will. Works against localhost, Docker or Render (change BASE).
# PREDICT FIRST: what happens if the server isn't running?
import json, time, urllib.request, urllib.error
BASE = "http://127.0.0.1:8000"
try:
    print(json.loads(urllib.request.urlopen(BASE + "/health", timeout=5).read()))
    req = urllib.request.Request(BASE + "/triage", data=json.dumps({"text": "Box crushed"}).encode(),
                                 headers={"Content-Type": "application/json"})
    start = time.time()
    print(json.loads(urllib.request.urlopen(req, timeout=30).read()), f"{time.time()-start:.2f}s round trip")
except urllib.error.URLError as e:
    print("Can't reach the API:", e.reason, "-> is uvicorn/docker running? Render free tier asleep?")
