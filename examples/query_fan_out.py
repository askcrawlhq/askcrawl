from askcrawl import AskCrawl

client = AskCrawl()
prompts = ["best standing desk for a small apartment", "is a heat pump worth it in a cold climate", "how to choose a running shoe for beginners"]
run = client.ask_many(prompts, ["chatgpt.web", "perplexity.web"], country="US",
                      max_price="0.04", idempotency_key="docs-fanout-en-1")
print(len(run.answered), "answers, cost $" + run.charged)
for a in run.answered:
    print(a["engine"], "|", a["prompt"])
    for q in a["search_queries"] or []:
        print("   ", q)
