# Cost vs accuracy: where does paying more stop being worth it?
# PREDICT FIRST: what's the cost per extra correct ticket going from mid to big?
models = [("small", 0.04, 0.86), ("mid", 0.20, 0.91), ("big", 3.66, 0.94)]   # $/1k tickets, accuracy
for (n1, c1, a1), (n2, c2, a2) in zip(models, models[1:]):
    extra_correct = (a2 - a1) * 1000
    print(f"{n1}->{n2}: +{extra_correct:.0f} correct per 1,000 for +${c2-c1:.2f} = ${(c2-c1)/extra_correct:.3f} per extra correct ticket")
# Compare that with what a WRONG triage costs Northwind (agent time, angry customer). That's the decision.
