from askcrawl import AskCrawl

client = AskCrawl()
prompts = ["best standing desk for a small apartment", "is a heat pump worth it in a cold climate", "how to choose a running shoe for beginners"]
job = dict(prompts=prompts,
           engines=["chatgpt.web", "perplexity.web"], country="US")
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.015" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.015", idempotency_key="docs-fanout-en-1")
print(len(run.answered), "answers, cost $" + run.charged)
for a in run.answered:
    print(a["engine"], "|", a["prompt"])
    for q in a["search_queries"] or []:
        print("   ", q)
