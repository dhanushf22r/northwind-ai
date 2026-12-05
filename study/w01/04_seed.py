# Concept 4: a fixed seed makes "random" data reproducible. Everyone who runs it gets the same tickets.
# PREDICT FIRST: will the two printed lists be the same? Will they be the same if you run the script again?
import random

random.seed(42)
first = [random.choice(["billing", "damaged_goods", "delivery_delay"]) for _ in range(5)]
random.seed(42)
second = [random.choice(["billing", "damaged_goods", "delivery_delay"]) for _ in range(5)]
print(first)
print(second)

# CHANGE ONE THING: delete the second random.seed(42). What changes, and why would that break
# "the dataset reproduces the 95-hour baseline" for anyone else running your repo?
