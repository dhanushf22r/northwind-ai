# Concept: prove ONE change with numbers. Same golden set, two prompt versions, one table.
# PREDICT FIRST: did v2 improve overall? Did it break anything?
runs = {
    "v1": {"order_status": (8, 10), "policy": (4, 10), "refusals": (9, 10)},
    "v2": {"order_status": (8, 10), "policy": (8, 10), "refusals": (7, 10)},   # policy up, refusals down!
}
print(f"{'type':14}{'v1':>8}{'v2':>8}{'change':>9}")
for t in runs["v1"]:
    a = runs["v1"][t][0] / runs["v1"][t][1]; b = runs["v2"][t][0] / runs["v2"][t][1]
    print(f"{t:14}{a:>8.0%}{b:>8.0%}{b-a:>+9.0%}")
tot = lambda v: sum(p for p, _ in runs[v].values()) / sum(n for _, n in runs[v].values())
print(f"{'overall':14}{tot('v1'):>8.0%}{tot('v2'):>8.0%}{tot('v2')-tot('v1'):>+9.0%}")
# A regression hidden by an overall gain is exactly what Priya is afraid of. Always show per-type.
