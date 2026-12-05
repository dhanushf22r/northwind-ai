# Pattern 1: prompt chaining: split one big job into small steps, each feeding the next.
# These "steps" are fake functions so you can see the PATTERN without an API key.
# PREDICT FIRST: what does the final line print?
def extract(ticket):   return {"order": "NW-1189", "problem": "late", "text": ticket}
def classify(info):    return {**info, "category": "delivery_delay"}
def draft_reply(info): return f"Sorry about order {info['order']}: it's {info['problem']}, we're chasing it."

ticket = "Where is NW-1189?? 6 days late"
step1 = extract(ticket)
step2 = classify(step1)
print(draft_reply(step2))
# Why chain instead of one giant prompt? Each step is small, testable, and you can see WHICH step broke.
# CHANGE ONE THING: make extract() return order=None. Where should the chain stop, and what should it say?
