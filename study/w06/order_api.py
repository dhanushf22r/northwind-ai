# A fake order-status API for the agent's tools to call. Setup: pip install fastapi uvicorn
# Run:  uvicorn study.w06.order_api:app --reload    (from the repo root)   then open http://127.0.0.1:8000/docs
# PREDICT FIRST: what status code does /orders/NW-0000 return?
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Northwind fake order API")
ORDERS = {"NW-1189": {"status": "at Leeds depot", "shipment": "SH-77"},
          "NW-2001": {"status": "delivered", "shipment": "SH-12"}}

@app.get("/orders/{order_id}")
def get_order(order_id: str):
    if order_id not in ORDERS:
        raise HTTPException(status_code=404, detail="order not found")
    return {"order_id": order_id, **ORDERS[order_id]}
