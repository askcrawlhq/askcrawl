from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
queries = ["how long does a heat pump last", "is creatine safe for women", "best time to visit japan",
           "how to remove red wine stain", "what is a good credit score", "how to lower cortisol"]
job = dict(prompts=queries,
           engines=["google.ai_overview"], country="US", tier="basic")
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.0096" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.0096", idempotency_key="docs-aio-1")
print(len(run.answered), "of", len(run), "queries had an AI Overview, cost $" + run.charged)
sites = Counter(urlsplit(c["url"]).netloc.removeprefix("www.") for c in run.citations())
for site, n in sites.most_common(6):
    print(n, site)
run.to_csv("ai-overviews.csv")
