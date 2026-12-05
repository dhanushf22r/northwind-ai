# Warm-up A: a ticket is just a dictionary.
# PREDICT FIRST: what are the 3 printed lines?

ticket = {
    "id": "T-0042",
    "complaint": "Pallet for order NW-1189 still not delivered, it's been 9 days!!",
    "category": "delivery_delay",
    "urgency": "high",
}

print(ticket["category"])          # read one value by its key
print(ticket.get("sentiment", "missing"))   # .get() gives a default instead of crashing
ticket["sentiment"] = "angry"      # add a new key
print(len(ticket))                 # how many keys now?

# CHANGE ONE THING: replace ticket.get("sentiment", "missing") with ticket["sentiment"]
# and move it ABOVE the line that adds sentiment. What error do you get, and why?
