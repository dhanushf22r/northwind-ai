# Concept 4: asking for JSON is not the same as getting JSON. Parse defensively and count failures.
# PREDICT FIRST: how many of these replies parse cleanly?
import json

replies = [
    '{"category": "billing", "urgency": "medium"}',
    'Sure! Here is the JSON: {"category": "damaged_goods", "urgency": "high"}',
    '```json\n{"category": "delivery_delay", "urgency": "low"}\n```',
    '{"category": "shipping_issue", "urgency": "HIGH"}',
]
ALLOWED = {"billing", "damaged_goods", "delivery_delay", "lost_shipment", "other"}

for r in replies:
    try:
        data = json.loads(r)
        ok = data.get("category") in ALLOWED
        print("parsed ", "valid " if ok else "INVALID LABEL", data)
    except json.JSONDecodeError:
        print("FAILED to parse:", r[:45].replace("\n", " "))

# Lesson: count (a) unparseable replies and (b) parseable-but-wrong-label replies. Both are failures.
# CHANGE ONE THING: write a rescue step that cuts out the text between the first { and the last }.
