# Concept 6: a confusion matrix shows WHICH categories get mixed up, not just how many.
# PREDICT FIRST: which pair of categories will be confused most?
from collections import Counter

truth = ["damaged_goods", "damaged_goods", "delivery_delay", "lost_shipment", "lost_shipment",
         "lost_shipment", "billing", "delivery_delay", "damaged_goods", "billing"]
pred  = ["damaged_goods", "delivery_delay", "delivery_delay", "delivery_delay", "lost_shipment",
         "delivery_delay", "billing", "delivery_delay", "damaged_goods", "other"]

pairs = Counter(zip(truth, pred))          # counts (true, predicted) pairs
labels = sorted(set(truth) | set(pred))

print("true \\ pred".ljust(16) + "".join(l[:8].rjust(9) for l in labels))
for t in labels:
    print(t[:15].ljust(16) + "".join(str(pairs[(t, p)]).rjust(9) for p in labels))

# Read it: the diagonal = correct. Anything off the diagonal = a specific mix-up.
# CHANGE ONE THING: which mix-up would cost Northwind most money? (A lost pallet treated
# as a "delay" waits days longer.) That's the one you'd add more training examples for.
