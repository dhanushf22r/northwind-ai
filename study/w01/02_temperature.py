# Concept 2: temperature reshapes the model's probabilities before it picks a token.
# PREDICT FIRST: at temperature 0.2, how likely is the top word? At 2.0?
import math

scores = {"late": 2.0, "lost": 1.0, "damaged": 0.5, "purple": -1.0}   # raw model scores (logits)

def probabilities(scores, temperature):
    exps = {w: math.exp(s / temperature) for w, s in scores.items()}
    total = sum(exps.values())
    return {w: round(e / total, 3) for w, e in exps.items()}

for t in [0.2, 1.0, 2.0]:
    print(f"temperature {t}:", probabilities(scores, t))

# Low temperature = almost always the top word (good for triage, JSON, facts).
# High temperature = more variety, more chance of nonsense like "purple" (bad for Northwind).
# CHANGE ONE THING: what does temperature 0.01 do? Why do people say "temperature 0" for extraction tasks?
