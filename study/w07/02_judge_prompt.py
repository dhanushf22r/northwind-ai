# Concept: LLM-as-judge: a second model grades answers against a rubric. Here we build the prompt + parse.
# PREDICT FIRST: what score does the parser extract, and what happens if the judge returns prose?
import json, re
RUBRIC = "Score 1-5. 5 = correct and cites the order or policy. 1 = wrong or invented."
def judge_prompt(question, answer, reference):
    return (f"You are grading a support answer.\nRubric: {RUBRIC}\nQuestion: {question}\n"
            f"Reference answer: {reference}\nCandidate answer: {answer}\n"
            'Reply with JSON only: {"score": <1-5>, "reason": "<one sentence>"}')
def parse(raw):
    try: return json.loads(raw)["score"]
    except Exception:
        m = re.search(r"\b([1-5])\b", raw)           # rescue: first digit 1-5
        return int(m.group(1)) if m else None
print(judge_prompt("Refund window?", "14 days", "30 days from delivery"))
for raw in ['{"score": 1, "reason": "wrong window"}', "I'd give this a 2 out of 5.", "Hard to say."]:
    print(repr(raw), "->", parse(raw))
# Judges have biases (prefer longer answers, prefer their own style). Week 28 goes deep. Spot-check by hand.
