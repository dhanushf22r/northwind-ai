# Pattern 3: parallel fan-out / fan-in: run independent lookups at the same time, then combine.
# PREDICT FIRST: roughly how long will the sequential run take? The parallel one?
import time
from concurrent.futures import ThreadPoolExecutor

def order_lookup(t):    time.sleep(1.0); return {"order_status": "at Leeds depot"}
def customer_lookup(t): time.sleep(1.0); return {"customer_tier": "gold"}
def sentiment(t):       time.sleep(1.0); return {"sentiment": "angry"}
steps = [order_lookup, customer_lookup, sentiment]
ticket = "Pallet NW-1189 six days late"

start = time.time()
seq = {}
for s in steps: seq.update(s(ticket))
print(f"sequential: {time.time()-start:.1f}s", seq)

start = time.time()
with ThreadPoolExecutor() as pool:
    results = list(pool.map(lambda s: s(ticket), steps))    # fan-out
combined = {k: v for r in results for k, v in r.items()}     # fan-in
print(f"parallel  : {time.time()-start:.1f}s", combined)
# The catch: parallel LLM calls are faster but cost the same tokens, sometimes more if every branch
# gets the full ticket. CHANGE ONE THING: make customer_lookup sleep 3s. What sets the parallel time now?
