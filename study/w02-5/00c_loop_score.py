# Warm-up C: loop over two lists side by side and count matches. This is the core of every eval.
# PREDICT FIRST: what score will print?

truth = ["billing", "damaged_goods", "delivery_delay", "billing", "lost_shipment"]
guess = ["billing", "delivery_delay", "delivery_delay", "billing", "other"]

correct = 0
for t, g in zip(truth, guess):     # zip pairs item 1 with item 1, item 2 with item 2...
    if t == g:
        correct += 1

print(f"{correct}/{len(truth)} correct = {correct / len(truth):.0%}")

# CHANGE ONE THING: print the ticket number of every wrong guess.
# Hint: enumerate(zip(truth, guess)) gives you a counter too.
