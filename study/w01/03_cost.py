# Concept 3: you pay per token, and output tokens usually cost more than input tokens.
# PREDICT FIRST: which costs more per month, the long prompt or the long answer?
# Prices are EXAMPLES in dollars per 1 million tokens. Use real prices from OpenRouter in Week 2.
PRICE_IN, PRICE_OUT = 0.50, 1.50

def cost(tokens_in, tokens_out, tickets):
    per_ticket = tokens_in / 1e6 * PRICE_IN + tokens_out / 1e6 * PRICE_OUT
    return per_ticket * tickets

print(f"short prompt, short answer: ${cost(300, 30, 60000):.2f} per month")
print(f"long prompt,  short answer: ${cost(2000, 30, 60000):.2f} per month")
print(f"short prompt, long answer : ${cost(300, 400, 60000):.2f} per month")

# 60,000 tickets = 2,000 a day for 30 days.
# CHANGE ONE THING: set PRICE_OUT to 10x PRICE_IN (common for big models). Which design wins now?
