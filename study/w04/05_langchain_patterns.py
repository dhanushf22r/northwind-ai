# The same patterns in LangChain: RunnableParallel (fan-out) and RunnableBranch (routing).
# Setup: pip install langchain langchain-openai. This file needs NO API key: the steps are plain functions.
# PREDICT FIRST: what keys does the parallel result have? Which branch does each ticket take?
from langchain_core.runnables import RunnableLambda, RunnableParallel, RunnableBranch

enrich = RunnableParallel(
    order=RunnableLambda(lambda t: "at Leeds depot"),
    tier=RunnableLambda(lambda t: "gold"),
    text=RunnableLambda(lambda t: t),
)
print(enrich.invoke("Pallet NW-1189 late"))

route = RunnableBranch(
    (lambda t: "invoice" in t.lower(), RunnableLambda(lambda t: "-> Finance")),
    (lambda t: "crushed" in t.lower(), RunnableLambda(lambda t: "-> Claims")),
    RunnableLambda(lambda t: "-> Support"),          # default branch
)
for t in ["Invoice wrong", "Box crushed", "Rude driver"]:
    print(t, route.invoke(t))
# In the mission you'll swap these lambdas for real chains (the Week 3 classifier, an order lookup).
