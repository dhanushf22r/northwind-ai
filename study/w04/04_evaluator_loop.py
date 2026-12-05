# Pattern 4: evaluator-optimizer: generate, check, improve, with a STOP condition so it can't loop forever.
# PREDICT FIRST: how many attempts before it stops, and does it pass?
def generate(ticket, feedback):
    drafts = ["Sorry.", "Sorry, we're checking.", "Sorry, order NW-1189 is at Leeds; update by 5 pm today."]
    return drafts[min(len(feedback), len(drafts) - 1)]

def evaluate(reply):
    problems = []
    if "NW-" not in reply: problems.append("mention the order number")
    if "by" not in reply:  problems.append("give a time")
    return problems

feedback, MAX_TRIES = [], 3
for attempt in range(1, MAX_TRIES + 1):
    reply = generate("NW-1189 late", feedback)
    problems = evaluate(reply)
    print(f"try {attempt}: {reply!r} -> {problems or 'PASS'}")
    if not problems: break
    feedback.append(problems)
else:
    print("gave up after", MAX_TRIES, "tries -> send to a human")
# CHANGE ONE THING: set MAX_TRIES = 2. What happens, and why is "send to a human" the right fallback?
