# RAG step 1: split documents into chunks small enough to retrieve precisely.
# PREDICT FIRST: how many chunks, and does any chunk cut a sentence in half?
doc = ("Refund policy. Refunds are issued within 30 days of delivery. Damaged goods need a photo. "
       "Perishables must be reported within 24 hours. Refunds go back to the original payment method. "
       "Business customers on contract follow their contract terms instead.")
def chunk_by_chars(text, size=80, overlap=20):
    out, i = [], 0
    while i < len(text):
        out.append(text[i:i+size]); i += size - overlap
    return out
def chunk_by_sentences(text, max_sentences=2):
    s = [x.strip() + "." for x in text.split(".") if x.strip()]
    return [" ".join(s[i:i+max_sentences]) for i in range(0, len(s), max_sentences)]
for name, chunks in [("chars", chunk_by_chars(doc)), ("sentences", chunk_by_sentences(doc))]:
    print(f"\n{name}: {len(chunks)} chunks")
    for c in chunks: print("  |", c)
# Week 12 compares chunking strategies properly. CHANGE ONE THING: set overlap=0. What gets lost at the edges?
