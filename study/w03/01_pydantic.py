# Concept 1: Pydantic turns "I hope the model returns the right shape" into a checked contract.
# Setup: pip install pydantic   (installed with LangChain anyway)
# PREDICT FIRST: which of the three replies passes validation?
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class TicketTriage(BaseModel):
    category: Literal["billing", "damaged_goods", "delivery_delay", "lost_shipment", "other"]
    urgency: Literal["low", "medium", "high"]
    sentiment: Literal["positive", "neutral", "negative"]
    team: str = Field(description="Which Northwind team should handle it")

replies = [
    {"category": "billing", "urgency": "medium", "sentiment": "negative", "team": "Finance"},
    {"category": "shipping_issue", "urgency": "high", "sentiment": "negative", "team": "Ops"},
    {"category": "damaged_goods", "urgency": "URGENT", "sentiment": "negative"},
]
for r in replies:
    try:
        print("VALID  ", TicketTriage(**r))
    except ValidationError as e:
        print("INVALID", [err["loc"][0] for err in e.errors()])

# CHANGE ONE THING: give "team" a default of "Support". Which reply changes result, and why?
