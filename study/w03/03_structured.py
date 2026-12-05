# Concept 3: structured output: the model fills your Pydantic class instead of free text.
# Setup: as 02.  PREDICT FIRST: will result.category be a string or something else?
import os
from typing import Literal
from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

for line in open(".env"):
    if "=" in line and not line.startswith("#"):
        k, v = line.strip().split("=", 1); os.environ.setdefault(k, v)

class TicketTriage(BaseModel):
    category: Literal["billing", "damaged_goods", "delivery_delay", "lost_shipment", "other"]
    urgency: Literal["low", "medium", "high"]
    sentiment: Literal["positive", "neutral", "negative"]
    team: str = Field(description="Northwind team: Finance, Claims, Ops or Support")

llm = ChatOpenAI(model="openai/gpt-4o-mini", temperature=0,
                 base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
prompt = ChatPromptTemplate.from_messages([("system", "Triage this Northwind ticket."), ("user", "{ticket}")])
chain = prompt | llm.with_structured_output(TicketTriage)

result = chain.invoke({"ticket": "Driver left 12 boxes in the rain, labels unreadable, customer angry"})
print(result)
print(result.category, "|", result.team)

# CHANGE ONE THING: add a field `summary: str`. Does the model fill it without you changing the prompt?
