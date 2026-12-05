# The real version with a vector database. Setup: pip install chromadb
# Not run when written. Chroma downloads a small embedding model on first use.
# PREDICT FIRST: will "money back" find the refund chunk even though the word "refund" isn't in the query?
import chromadb
client = chromadb.Client()                       # in-memory; PersistentClient(path=...) to keep it
col = client.create_collection("policies")
col.add(ids=["refund-1", "refund-2", "ship-1"],
        documents=["Refunds are issued within 30 days of delivery.",
                   "Perishables must be reported within 24 hours of delivery.",
                   "We ship to the UK and Ireland within 3 working days."],
        metadatas=[{"doc": "refund_policy"}, {"doc": "refund_policy"}, {"doc": "shipping_policy"}])
res = col.query(query_texts=["how long until I get my money back?"], n_results=2)
for cid, doc, dist in zip(res["ids"][0], res["documents"][0], res["distances"][0]):
    print(f"{dist:.3f}  [{cid}] {doc}")
# Real embeddings match MEANING ("money back" ~ "refund"), which the Week 9 word-count toy couldn't.
