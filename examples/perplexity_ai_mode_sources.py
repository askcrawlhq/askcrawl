import csv
from collections import defaultdict
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
keywords = ["best password manager for families", "how to insulate an attic", "email marketing software for nonprofits",
            "is oat milk healthier than cow milk", "best time to buy plane tickets"]
job = dict(prompts=keywords,
           engines=["perplexity.web", "google.ai_mode"], country="US")
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.0315" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.0315", idempotency_key="docs-export-sources-1")
rows = run.citations()
with open("sources.csv", "w", newline="", encoding="utf-8-sig") as f:
    table = csv.writer(f)
    table.writerow(["keyword", "engine", "title", "url", "used_in_answer"])
    table.writerows([c["prompt"], c["engine"], c["title"], c["url"], c["cited"]] for c in rows)
print(len(run.answered), "answers,", len(rows), "source rows, cost $" + run.charged)
sites = defaultdict(set)
for c in rows:
    sites[c["prompt"], c["engine"]].add(urlsplit(c["url"]).netloc.removeprefix("www."))
for k in keywords:
    p, g = sites[k, "perplexity.web"], sites[k, "google.ai_mode"]
    print(k, "| Perplexity", len(p), "sites, AI Mode", len(g), "sites, both", sorted(p & g))
