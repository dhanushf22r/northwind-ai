# Concept: a golden set = questions with known correct answers, run the SAME way every time.
# PREDICT FIRST: what's the pass rate, and which question type fails?
golden = [
    {"q": "Where is NW-1189?",              "must_contain": ["Leeds"],         "type": "order_status"},
    {"q": "What's the refund window?",      "must_contain": ["30 days"],       "type": "policy"},
    {"q": "Can you cancel NW-2001?",        "must_contain": ["delivered"],     "type": "order_status"},
    {"q": "Do you ship to Ireland?",        "must_contain": ["yes", "Ireland"],"type": "policy"},
]
def agent(q):   # stand-in for your agent
    return {"Where is NW-1189?": "It's at the Leeds depot.",
            "What's the refund window?": "Refunds within 14 days.",          # WRONG (policy says 30)
            "Can you cancel NW-2001?": "It was already delivered, so no.",
            "Do you ship to Ireland?": "Yes, we ship to Ireland."}[q]
results = []
for item in golden:
    answer = agent(item["q"])
    passed = all(s.lower() in answer.lower() for s in item["must_contain"])
    results.append((item["type"], passed))
    print("PASS" if passed else "FAIL", "|", item["q"], "->", answer)
print(f"pass rate: {sum(p for _, p in results)}/{len(results)}")
# CHANGE ONE THING: add a pass rate PER TYPE. Why is that more useful to Priya than one number?
