from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
prompts = ["best espresso machine for beginners", "how to choose a home security camera", "best payroll software for a small business"]
run = client.ask_many(prompts, "gemini.web", samples=3, country="US", max_price="0.05", idempotency_key="docs-gemini-en-1")
print(len(run.answered), "answers,", len(run.citations()), "sources, cost $" + run.charged)
for name in run.recommendations()[:8]:
    print(name["name"], "recommended in", name["count"], "answers")
sites = Counter()                                # answers that list the site
for a in run.answered:
    sites.update({urlsplit(c["url"]).netloc.removeprefix("www.") for c in a["citations"] or []})
for site, n in sites.most_common(5):
    print(n, site)
