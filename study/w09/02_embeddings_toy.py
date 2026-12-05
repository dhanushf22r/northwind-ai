# Concept: embeddings turn text into vectors; similar meaning -> similar direction (cosine similarity).
# This toy uses word counts instead of a neural model, but the maths of "closeness" is the same.
# PREDICT FIRST: which document is closest to the question?
import math
from collections import Counter
def vec(text): return Counter(text.lower().replace("?", "").split())
def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a)
    return dot / (math.sqrt(sum(v*v for v in a.values())) * math.sqrt(sum(v*v for v in b.values())))
docs = {"refund_policy": "refunds are issued within 30 days of delivery for damaged goods",
        "shipping_policy": "we ship to the uk and ireland within 3 working days",
        "returns_form": "use the returns form to send damaged goods back"}
q = vec("how many days do refunds take?")
for name, text in sorted(docs.items(), key=lambda kv: -cosine(q, vec(kv[1]))):
    print(f"{cosine(q, vec(text)):.2f}  {name}")
# Weakness of word counts: "money back" wouldn't match "refund". Real embeddings fix that: they capture MEANING.
