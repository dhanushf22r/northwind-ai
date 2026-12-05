# Concept: debugging with traces. Find WHICH step produced the wrong refund answer.
# PREDICT FIRST: which step is the root cause: retrieval, the model, or the tool?
trace = [
    {"step": "classify",      "output": "refund_question",                 "ms": 410},
    {"step": "tool:policy",   "output": None, "error": "no policy tool",   "ms": 2},
    {"step": "llm:answer",    "input_context": "(no policy text provided)",
     "output": "Refunds are processed within 14 days.",                    "ms": 1300},
]
for s in trace:
    flag = " <-- look here" if s.get("error") or s.get("input_context", "").startswith("(no") else ""
    print(f"{s['step']:13} {s['ms']:>5}ms  {s.get('error') or s['output']}{flag}")
# The model didn't "lie randomly": it answered with NO policy in its context. Root cause = missing knowledge.
# That's exactly why Week 11 (RAG) exists. CHANGE ONE THING: what would you add so this fails LOUDLY next time?
