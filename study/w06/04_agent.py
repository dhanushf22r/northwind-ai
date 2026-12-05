# The real thing: a LangChain agent with tools and short-term memory.
# Setup: pip install langchain langchain-openai langgraph   OPENROUTER_API_KEY in .env
# Not run when written: APIs move fast. Paste any error to Claude.
# PREDICT FIRST: for "Where is NW-1189?", which tools will the agent call, in what order?
import os
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver

for line in open(".env"):
    if "=" in line and not line.startswith("#"):
        k, v = line.strip().split("=", 1); os.environ.setdefault(k, v)

@tool
def lookup_order(order_id: str) -> dict:
    """Look up a Northwind order's status and shipment id. Read-only."""
    return {"NW-1189": {"status": "at Leeds depot", "shipment": "SH-77"}}.get(order_id, {"error": "not found"})

@tool
def check_shipment(shipment_id: str) -> dict:
    """Get the ETA and last scan for a shipment. Read-only."""
    return {"SH-77": {"eta": "Thu 5 pm", "last_scan": "Leeds, 2 days ago"}}.get(shipment_id, {"error": "not found"})

llm = ChatOpenAI(model="openai/gpt-4o-mini", temperature=0,
                 base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
agent = create_agent(model=llm, tools=[lookup_order, check_shipment],
                     system_prompt="You are Northwind support. Use tools; never guess order facts.",
                     checkpointer=InMemorySaver())          # short-term memory per thread
cfg = {"configurable": {"thread_id": "customer-42"}}
for q in ["Where is NW-1189?", "And when will it arrive?"]:      # 2nd question relies on memory
    out = agent.invoke({"messages": [{"role": "user", "content": q}]}, cfg)
    print(q, "->", out["messages"][-1].content)
