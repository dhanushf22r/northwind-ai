# Concept 1: an LLM is a next-token predictor. Here is a tiny toy version built from word counts.
# PREDICT FIRST: after the word "pallet", what will the toy model predict next?
from collections import Counter, defaultdict

corpus = ("the pallet is late . the pallet is lost . the pallet is late again . "
          "the invoice is wrong . the driver is late").split()

next_words = defaultdict(Counter)
for word, nxt in zip(corpus, corpus[1:]):     # count which word follows which
    next_words[word][nxt] += 1

for word in ["pallet", "is", "the"]:
    counts = next_words[word]
    total = sum(counts.values())
    probs = {w: round(c / total, 2) for w, c in counts.most_common()}
    print(f"after '{word}':", probs)

# CHANGE ONE THING: add "the pallet is damaged ." to the corpus. How do the odds after "is" change?
# A real LLM does the same thing with billions of examples and a neural network instead of counts.
