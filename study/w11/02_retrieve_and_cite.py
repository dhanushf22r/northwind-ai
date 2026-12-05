# RAG steps 2-3: retrieve the best chunks, then build a prompt that forces citations.
# PREDICT FIRST: which chunk ids get retrieved for the perishables question?
import math
from collections import Counter
chunks = {
    "refund-1": "Refunds are issued within 30 days of delivery.",
    "refund-2": "Perishables must be reported within 24 hours of delivery.",
    "refund-3": "Damaged goods need a photo before a refund is approved.",
    "ship-1":   "We ship to the UK and Ireland within 3 working days.",
}
def vec(t): return Counter(t.lower().replace(".", "").replace("?", "").split())
def cos(a, b):
    d = sum(a[w]*b[w] for w in a); return d / (math.sqrt(sum(v*v for v in a.values()))*math.sqrt(sum(v*v for v in b.values())) or 1)
def retrieve(q, k=2):
    return sorted(chunks.items(), key=lambda kv: -cos(vec(q), vec(kv[1])))[:k]
question = "How quickly must perishables be reported?"
hits = retrieve(question)
context = "\n".join(f"[{cid}] {text}" for cid, text in hits)
prompt = (f"Answer using ONLY the sources below. Cite source ids in brackets. "
          f"If the answer isn't in the sources, say you don't know.\n\nSources:\n{context}\n\nQuestion: {question}")
print(prompt)
# CHANGE ONE THING: ask "Do you deliver to France?". What SHOULD the model answer given these sources?
