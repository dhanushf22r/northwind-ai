# pytest: run with   pip install pytest && pytest study/w07/test_triage.py -v
# Tests turn "it seemed to work" into "it works, and I'll know the moment it doesn't".
ALLOWED = {"billing", "damaged_goods", "delivery_delay", "lost_shipment", "other"}

def triage(text):     # stand-in; in your repo import the real one
    return {"category": "billing" if "charged" in text.lower() else "other", "urgency": "medium"}

def test_returns_allowed_category():
    assert triage("Charged twice")["category"] in ALLOWED

def test_billing_detected():
    assert triage("I was charged twice")["category"] == "billing"

def test_has_urgency():
    assert triage("anything")["urgency"] in {"low", "medium", "high"}
