# Concept 5: score predictions per field. One overall number hides where the model is weak.
# PREDICT FIRST: which field will score higher, category or urgency?

truth = [
    {"category": "billing",        "urgency": "medium"},
    {"category": "delivery_delay", "urgency": "high"},
    {"category": "damaged_goods",  "urgency": "high"},
    {"category": "lost_shipment",  "urgency": "low"},
    {"category": "damaged_goods",  "urgency": "medium"},
]
pred = [
    {"category": "billing",        "urgency": "low"},
    {"category": "delivery_delay", "urgency": "high"},
    {"category": "delivery_delay", "urgency": "high"},
    {"category": "lost_shipment",  "urgency": "medium"},
    None,                                   # model returned junk (invalid JSON)
]

for field in ["category", "urgency"]:
    correct = sum(1 for t, p in zip(truth, pred) if p and p.get(field) == t[field])
    print(f"{field:9}: {correct}/{len(truth)} = {correct/len(truth):.0%}")

valid = sum(1 for p in pred if p)
print(f"valid JSON: {valid}/{len(pred)}")

# CHANGE ONE THING: add "both fields right" accuracy. Why is it always <= the lower of the two?
