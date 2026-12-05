# Boss-fight prep: score AI readiness on five areas (1-5), weighted. Practise defending each number.
# PREDICT FIRST: which area drags the total down most?
areas = {   # area: (score 1-5, weight, evidence you'd cite)
    "Data":       (3, 0.30, "500 labelled tickets, but order data lives in an old database"),
    "Skills":     (2, 0.20, "nobody internally has shipped an LLM system"),
    "Process":    (2, 0.20, "triage rules differ between agents (sticky notes!)"),
    "Leadership": (4, 0.15, "CEO sponsor, wants results fast"),
    "Culture":    (2, 0.15, "'NEVER AGAIN' on the whiteboard: burned by the last bot"),
}
total = sum(score * w for score, w, _ in areas.values())
for name, (score, w, ev) in areas.items():
    print(f"{name:10} {score}/5  weight {w:.2f}  -> {ev}")
print(f"\nweighted readiness: {total:.2f} / 5")
# The uncomfortable truth usually hides in the LOWEST score with the HIGHEST weight.
# CHANGE ONE THING: change the weights to what Daniel would choose. Does the story change?
