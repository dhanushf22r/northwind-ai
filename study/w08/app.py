# Wrap the agent in an API. Setup: pip install fastapi uvicorn   Run: uvicorn study.w08.app:app --reload
# Then: curl -X POST localhost:8000/triage -H 'Content-Type: application/json' -d '{"text":"box crushed"}'
# PREDICT FIRST: what does GET /health return, and why do deploy platforms need it?
import os, time
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Northwind triage API")
MODEL = os.environ.get("MODEL_NAME", "openai/gpt-4o-mini")    # config from env, never hard-coded secrets

class TicketIn(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL}

@app.post("/triage")
def triage(ticket: TicketIn):
    start = time.time()
    category = "damaged_goods" if "crushed" in ticket.text.lower() else "other"   # swap in your real chain
    return {"category": category, "latency_ms": round((time.time() - start) * 1000, 1)}
