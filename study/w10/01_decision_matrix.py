# Architecture thinking: a weighted decision matrix makes trade-offs explicit and arguable.
# PREDICT FIRST: which option wins? Does it still win if Helen doubles the cost weight?
criteria = {"accuracy": 0.35, "cost": 0.30, "latency": 0.15, "ops_effort": 0.20}
options = {   # scores 1-5 (5 = best on that criterion)
    "Big hosted model":      {"accuracy": 5, "cost": 2, "latency": 3, "ops_effort": 5},
    "Small hosted + RAG":    {"accuracy": 4, "cost": 4, "latency": 4, "ops_effort": 4},
    "Fine-tuned FT0 local":  {"accuracy": 4, "cost": 5, "latency": 4, "ops_effort": 2},
}
for name, s in options.items():
    print(f"{name:22} {sum(s[c] * w for c, w in criteria.items()):.2f}")
# CHANGE ONE THING: set cost weight to 0.5 (and shrink the others). The tribunal is about THESE weights.
