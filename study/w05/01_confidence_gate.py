# MP1 idea: an evaluator pass that rejects low-confidence answers and sends them to a human.
# PREDICT FIRST: how many tickets go to the human queue at threshold 0.7?
results = [
    {"id": "T-1", "category": "billing",        "confidence": 0.95},
    {"id": "T-2", "category": "delivery_delay", "confidence": 0.62},
    {"id": "T-3", "category": "damaged_goods",  "confidence": 0.81},
    {"id": "T-4", "category": "other",          "confidence": 0.40},
    {"id": "T-5", "category": "lost_shipment",  "confidence": 0.71},
]
THRESHOLD = 0.7
auto  = [r for r in results if r["confidence"] >= THRESHOLD]
human = [r for r in results if r["confidence"] <  THRESHOLD]
print("auto-routed:", [r["id"] for r in auto])
print("to a human :", [r["id"] for r in human])
print(f"automation rate: {len(auto)/len(results):.0%}")
# The trade-off Sofia cares about: higher threshold = fewer mistakes, more manual work.
# CHANGE ONE THING: try 0.5 and 0.9. Which threshold would YOU recommend, and what would you measure to decide?
