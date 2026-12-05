# Warm-up B: JSONL = one JSON object per line. Training data is usually stored this way.
# PREDICT FIRST: how many lines will tickets.jsonl have, and what will the last print show?
import json

tickets = [
    {"id": "T-1", "complaint": "Invoice charged twice", "category": "billing", "urgency": "medium"},
    {"id": "T-2", "complaint": "Box arrived crushed", "category": "damaged_goods", "urgency": "high"},
    {"id": "T-3", "complaint": "Where is my parcel?", "category": "delivery_delay", "urgency": "low"},
]

# Write: one json.dumps() per line
with open("tickets.jsonl", "w") as f:
    for t in tickets:
        f.write(json.dumps(t) + "\n")

# Read it back: one json.loads() per line
loaded = []
with open("tickets.jsonl") as f:
    for line in f:
        loaded.append(json.loads(line))

print(len(loaded), "tickets loaded")
print(loaded[1]["category"])

# CHANGE ONE THING: open tickets.jsonl in VS Code. Why is it handy that each ticket is on its own line?
