# Concept: memory costs tokens. Every turn re-sends the history, so trim or summarise it.
# PREDICT FIRST: after trimming to the last 4 messages, is the customer's order number still there?
history = [
    ("user", "Hi, my order NW-1189 is late"), ("assistant", "Sorry! Checking NW-1189."),
    ("user", "It was due Monday"), ("assistant", "It's at the Leeds depot."),
    ("user", "Can you expedite?"), ("assistant", "I've flagged it to Ops."),
    ("user", "When will I hear back?"),
]
def trim(msgs, keep=4): return msgs[-keep:]
def words(msgs): return sum(len(m.split()) for _, m in msgs)

print("full   :", words(history), "words")
short = trim(history)
print("trimmed:", words(short), "words ->", short)
summary = ("system", "Summary so far: customer's order NW-1189 is late (due Monday), at Leeds, flagged to Ops.")
print("summary + trimmed keeps the key fact:", [summary] + short[-2:])
# CHANGE ONE THING: what's the risk of summarising? (Hint: who writes the summary, and can it be wrong?)
