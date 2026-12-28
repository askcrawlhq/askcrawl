from decimal import Decimal
import os

from openai import OpenAI

client = OpenAI(base_url="https://api.askcrawl.com/v1", api_key=os.environ["ASKCRAWL_API_KEY"])
prompt = "best crm for a small business"
prices = {}
for model in ("chatgpt.web", "perplexity.web"):
    body = {"prompts": [prompt], "engines": [model]}
    prices[model] = client.post("/answers/quote", cast_to=dict, body=body)["data"]["item"]["max_charge"]
total = sum(Decimal(p) for p in prices.values())
print("Maximum in USD", prices, "total", total)
if total != Decimal("0.005") or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
for model, price in prices.items():
    reply = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        extra_headers={"X-Max-Price": price, "Idempotency-Key": f"docs-compat-{model}-1"},
    )
    print(model, len(reply.choices[0].message.content), "characters, cost $" + reply.askcrawl["charged"])
    for source in reply.search_results[:2]:
        print("  ", source["url"], {True: "used", False: "listed"}.get(source.get("cited"), "unknown"))
