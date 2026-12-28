from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
prompts = ["best espresso machine for beginners", "how to choose a home security camera", "best payroll software for a small business"]
job = dict(prompts=prompts,
           engines=["gemini.web"], samples=3, country="US")
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.02025" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.02025", idempotency_key="docs-gemini-en-1")
print(len(run.answered), "answers,", len(run.citations()), "sources, cost $" + run.charged)
for name in run.recommendations()[:8]:
    print(name["name"], "recommended in", name["count"], "answers")
sites = Counter()                                # answers that list the site
for a in run.answered:
    sites.update({urlsplit(c["url"]).netloc.removeprefix("www.") for c in a["citations"] or []})
for site, n in sites.most_common(5):
    print(n, site)
