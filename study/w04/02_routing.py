# Pattern 2: routing: classify first, then send the ticket to a specialised handler.
# PREDICT FIRST: which handler runs for each ticket?
def handle_billing(t):  return "Finance queue: check invoice"
def handle_damage(t):   return "Claims queue: request photos"
def handle_delay(t):    return "Ops queue: track shipment"
def handle_other(t):    return "Support queue: human review"

ROUTES = {"billing": handle_billing, "damaged_goods": handle_damage, "delivery_delay": handle_delay}

def classify(t):   # stand-in for the Week 3 chain
    t = t.lower()
    if "invoice" in t or "charged" in t: return "billing"
    if "crushed" in t or "broken" in t:  return "damaged_goods"
    if "late" in t or "where" in t:      return "delivery_delay"
    return "other"

for t in ["Charged twice!", "Box crushed", "Where is my pallet", "Driver was rude"]:
    category = classify(t)
    print(f"{t:22} -> {category:15} -> {ROUTES.get(category, handle_other)(t)}")
# CHANGE ONE THING: add a lost_shipment route. Why is a dictionary of handlers easier than if/elif?
