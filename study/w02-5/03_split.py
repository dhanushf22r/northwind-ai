# Concept 3: split into train and test with a fixed seed, and check for leakage.
# PREDICT FIRST: will the leak check find anything? Run it twice: are the splits identical?
import random

tickets = [{"id": f"T-{i:03d}", "complaint": f"complaint text {i % 90}"} for i in range(100)]
# note: i % 90 means tickets 90-99 repeat the text of tickets 0-9 -> hidden duplicates!

random.seed(42)                  # same seed = same shuffle every run (reproducible)
random.shuffle(tickets)
train, test = tickets[:80], tickets[80:]
print("train:", len(train), "test:", len(test))

# Leakage check: the same complaint TEXT must not appear in both sets.
train_texts = {t["complaint"] for t in train}
leaks = [t for t in test if t["complaint"] in train_texts]
print("leaked test tickets:", len(leaks))

# CHANGE ONE THING: fix the leak by removing duplicate complaints BEFORE shuffling.
# Hint: keep a set of texts you've already seen and skip repeats.
