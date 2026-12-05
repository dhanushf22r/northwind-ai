# MP1 shape: classify -> route -> enrich in parallel -> evaluate. Fake steps, real structure.
# PREDICT FIRST: which ticket ends up "needs_human" and why?
import re
from concurrent.futures import ThreadPoolExecutor

ORDERS = {"NW-1189": "at Leeds depot", "NW-2001": "delivered"}

def classify(text):
    t = text.lower()
    if "charged" in t or "invoice" in t: return "billing", 0.92
    if "crushed" in t or "broken" in t:  return "damaged_goods", 0.88
    if "where" in t or "late" in t:      return "delivery_delay", 0.75
    return "other", 0.35

def order_lookup(text):
    m = re.search(r"NW-\d+", text)
    return ORDERS.get(m.group(0), "unknown order") if m else "no order id"

def customer_tier(text):
    return "gold" if "NW-1189" in text else "standard"

def run(text):
    category, conf = classify(text)
    with ThreadPoolExecutor() as pool:                       # enrich in parallel
        order, tier = pool.map(lambda f: f(text), [order_lookup, customer_tier])
    status = "auto" if conf >= 0.7 and order != "unknown order" else "needs_human"   # evaluator
    return {"category": category, "confidence": conf, "order": order, "tier": tier, "status": status}

for t in ["Where is NW-1189? 6 days late", "Invoice charged twice", "Driver was rude", "Box crushed, order NW-9999"]:
    print(f"{t:32} -> {run(t)}")
# CHANGE ONE THING: add a route so gold-tier customers always go to a senior agent. Where does that rule belong?
