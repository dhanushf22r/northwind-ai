# Pricing your work: fixed price vs time & materials vs outcome-based, same project.
# PREDICT FIRST: which model is riskiest for YOU, and which for Helen?
days_estimate, day_rate = 40, 800
overrun = 1.25                                   # projects run over; this one by 25%
fixed_price = days_estimate * day_rate * 1.2     # fixed price includes a risk buffer
tm_cost = days_estimate * overrun * day_rate     # client pays for actual days
tickets_saved_per_month, value_per_ticket, share, months = 900, 6.0, 0.25, 12
outcome = tickets_saved_per_month * value_per_ticket * share * months
print(f"fixed price      : ${fixed_price:,.0f}  (you eat the overrun; client knows the number)")
print(f"time & materials : ${tm_cost:,.0f}  (client eats the overrun)")
print(f"outcome-based    : ${outcome:,.0f}  (you share the upside AND the risk it doesn't work)")
# Helen will push for a discount. You hold the price and trade SCOPE. CHANGE ONE THING: halve value_per_ticket.
