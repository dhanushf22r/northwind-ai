# Concept 5: version prompts like code, so you know exactly which prompt produced which numbers.
# PREDICT FIRST: what does the saved results line contain?
import json, hashlib, datetime

PROMPTS = {
    "v1": "Classify this ticket.",
    "v2": "You triage Northwind tickets. Categories: billing, damaged_goods, delivery_delay, "
          "lost_shipment, other. Urgency: low, medium, high. Reply with JSON only.",
}
version = "v2"
prompt = PROMPTS[version]
record = {"date": datetime.date.today().isoformat(), "prompt_version": version,
          "prompt_hash": hashlib.sha1(prompt.encode()).hexdigest()[:8],
          "model": "example-model", "accuracy": None}     # filled in by your experiment
print(json.dumps(record))

# Keep prompts in a file in git (prompts.py). When a number changes, you can see whether the prompt did.
# CHANGE ONE THING: edit one word in v2 and run again. What changed in the record?
