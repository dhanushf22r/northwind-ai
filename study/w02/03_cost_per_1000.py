# Concept 3: turn token usage into Helen's number: cost per 1,000 tickets.
# PREDICT FIRST: which model is cheapest per 1,000 tickets? Is it also the cheapest per token?
# Prices are EXAMPLES ($ per 1M tokens). Copy real ones from openrouter.ai/models.
models = {
    #  name           price_in  price_out  avg_prompt_tokens  avg_completion_tokens (from your runs)
    "small-cheap":    (0.10,    0.40,      320,               25),
    "mid":            (0.50,    1.50,      320,               25),
    "big-chatty":     (3.00,    15.00,     320,               180),   # adds explanations nobody asked for
}
for name, (p_in, p_out, t_in, t_out) in models.items():
    per_ticket = t_in / 1e6 * p_in + t_out / 1e6 * p_out
    print(f"{name:12} ${per_ticket*1000:7.3f} per 1,000 tickets   ${per_ticket*60000:8.2f} per month")

# 60,000 = 2,000 tickets/day x 30 days.
# CHANGE ONE THING: make big-chatty answer in 25 tokens (JSON only). How much cheaper does it get?
