# Concept: a tool is a typed function plus a description. The model only ever sees the SCHEMA.
# PREDICT FIRST: what does the model see for order_id: its type, its description, or the code?
import json
from pydantic import BaseModel, Field

class LookupOrder(BaseModel):
    """Look up the current status of a Northwind order. Read-only."""
    order_id: str = Field(description="Order id like NW-1189")

print(json.dumps(LookupOrder.model_json_schema(), indent=2))
# This JSON (name, description, parameters) is what gets sent to the model with every request.
# CHANGE ONE THING: delete the docstring. How would the model now know WHEN to use this tool?
