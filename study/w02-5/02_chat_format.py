# Concept 2: turn one ticket into ONE training example in chat format.
# The model learns: "when I see a message like this, I answer with exactly this JSON".
# PREDICT FIRST: how many messages are in the example, and what is the role of the last one?
import json

SYSTEM = ("You are Northwind's ticket triage assistant. "
          "Reply with JSON only: {\"category\": ..., \"urgency\": ...}")

ticket = {"complaint": "Box arrived crushed, the TVs inside are broken. Need a refund today.",
          "category": "damaged_goods", "urgency": "high"}

example = {
    "messages": [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": ticket["complaint"]},
        {"role": "assistant", "content": json.dumps({"category": ticket["category"],
                                                     "urgency": ticket["urgency"]})},
    ]
}

print(json.dumps(example, indent=2))

# CHANGE ONE THING: delete the assistant message. What would the model have to learn from now?
# (Answer: nothing. The assistant message IS the lesson.)
