# Concept: the tool loop. The model asks for a tool -> your code runs it -> result goes back -> repeat.
# The "model" here is scripted so you can watch the loop. PREDICT FIRST: how many loop turns?
ORDERS = {"NW-1189": {"status": "at Leeds depot", "shipment": "SH-77"}}
SHIPMENTS = {"SH-77": {"eta": "Thu 5 pm", "last_scan": "Leeds, 2 days ago"}}

def lookup_order(order_id):      return ORDERS.get(order_id, {"error": "not found"})
def check_shipment(shipment_id): return SHIPMENTS.get(shipment_id, {"error": "not found"})
TOOLS = {"lookup_order": lookup_order, "check_shipment": check_shipment}

def fake_model(history):
    """Stands in for the LLM: decides the next action from what it has seen so far."""
    seen = [h for h in history if h["role"] == "tool"]
    if len(seen) == 0: return {"tool": "lookup_order", "args": {"order_id": "NW-1189"}}
    if len(seen) == 1: return {"tool": "check_shipment", "args": {"shipment_id": seen[0]["content"]["shipment"]}}
    return {"answer": f"Your pallet is {seen[0]['content']['status']}, ETA {seen[1]['content']['eta']}."}

history = [{"role": "user", "content": "Where is NW-1189?"}]
for turn in range(1, 6):                         # MAX STEPS: never let an agent loop forever
    action = fake_model(history)
    if "answer" in action:
        print(f"turn {turn}: ANSWER -> {action['answer']}"); break
    result = TOOLS[action["tool"]](**action["args"])
    print(f"turn {turn}: called {action['tool']}({action['args']}) -> {result}")
    history.append({"role": "tool", "content": result})
# CHANGE ONE THING: make lookup_order return {"error": "not found"}. What should a good agent say then?
