# Concept 1: models read tokens, not words. Training cost and max length are counted in tokens.
# Setup once:  pip install transformers
# PREDICT FIRST: will "Pallet NW-1189 delayed at dock 7" be more or fewer tokens than words?
from transformers import AutoTokenizer

tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-1.5B-Instruct")  # downloads only the tokenizer (small)

text = "Pallet NW-1189 delayed at dock 7"
ids = tok.encode(text)

print("words :", len(text.split()))
print("tokens:", len(ids))
print("pieces:", [tok.decode([i]) for i in ids])

# CHANGE ONE THING: try a Northwind jargon word like "reefer" or "LTL", and a long angry ticket.
# Which text splits into the most pieces? Why might jargon cost more tokens?
