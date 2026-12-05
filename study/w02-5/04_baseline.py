# Concept 4: the "before" score. Ask the UNTUNED small model to triage tickets via Ollama.
# Setup once:  install Ollama, then in a terminal:  ollama pull qwen2.5:1.5b
# PREDICT FIRST: will the untuned model always return valid JSON? Always the right category?
import json
import urllib.request

SYSTEM = ("You are Northwind's ticket triage assistant. Categories: billing, damaged_goods, "
          "delivery_delay, lost_shipment, other. Urgency: low, medium, high. "
          "Reply with JSON only: {\"category\": ..., \"urgency\": ...}")

tickets = [
    "Invoice NW-881 charged twice this month",
    "Pallet hasn't moved from the Leeds depot in 6 days, customer furious",
    "The reefer unit failed, all the frozen stock is ruined",
    "can u tell me where my parcel is pls",
    "Driver left the boxes in the rain, labels unreadable",
]

def ask(complaint):
    body = {"model": "qwen2.5:1.5b", "stream": False,
            "messages": [{"role": "system", "content": SYSTEM},
                         {"role": "user", "content": complaint}]}
    req = urllib.request.Request("http://localhost:11434/api/chat",
                                 data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())["message"]["content"]

for c in tickets:
    raw = ask(c)
    try:
        parsed = json.loads(raw)
        print("OK  ", parsed, "<-", c[:40])
    except json.JSONDecodeError:
        print("BAD ", repr(raw[:60]), "<-", c[:40])   # not valid JSON: a real failure mode

# CHANGE ONE THING: remove the category list from SYSTEM. What happens to the categories it invents?
