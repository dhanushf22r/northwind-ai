# Concept 1: a chat request is a list of messages with roles. This is the shape every API uses.
# PREDICT FIRST: how many messages, and which one carries Northwind's rules?
import json

messages = [
    {"role": "system", "content": "You triage Northwind support tickets. Reply with JSON only."},
    {"role": "user", "content": "Example: 'Invoice charged twice'"},
    {"role": "assistant", "content": '{"category": "billing", "urgency": "medium"}'},   # few-shot example
    {"role": "user", "content": "Pallet stuck at Leeds for 6 days, customer furious"},  # the real ticket
]
print(json.dumps(messages, indent=2))
print("messages:", len(messages))

# system = the rules. user/assistant pairs before the last user message = few-shot examples.
# CHANGE ONE THING: add a second few-shot example for damaged goods. What does it cost? (more input tokens)
