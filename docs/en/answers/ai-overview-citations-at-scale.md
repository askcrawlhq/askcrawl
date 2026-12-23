# How do I collect Google AI Overview citations at scale with an API?

Send your keywords to AskCrawl's `google.ai_overview`: it returns the AI Overview text and the pages it links to, one row per keyword, for $0.0016 each, $1.60 per 1,000. The run below took six queries in the US and cost $0.0096.

## Run it

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/
```

```python
from collections import Counter
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
queries = ["how long does a heat pump last", "is creatine safe for women", "best time to visit japan",
           "how to remove red wine stain", "what is a good credit score", "how to lower cortisol"]
run = client.ask_many(queries, "google.ai_overview", country="US", max_price="0.05", idempotency_key="docs-aio-1")
print(len(run.answered), "of", len(run), "queries had an AI Overview, cost $" + run.charged)
sites = Counter(urlsplit(c["url"]).netloc.removeprefix("www.") for c in run.citations())
for site, n in sites.most_common(6):
    print(n, site)
run.to_csv("ai-overviews.csv")
```

Output on December 23, 2026:

```text
6 of 6 queries had an AI Overview, cost $0.0096
6 youtube.com
2 reddit.com
2 my.clevelandclinic.org
1 trane.com
1 carrier.com
1 energysage.com
```

Swap in your own keywords and the list at the end is the set of sites Google leans on in your topic.

## Going to thousands of keywords

One job takes up to 100 prompts and 500 answers, so split a long list into jobs and give each its own `idempotency_key`. If the script stops, run it again: finished jobs come back without a second charge.

| Keywords | Cost |
|--:|--:|
| 1,000 | $1.60 |
| 10,000 | $16 |
| 10,000 every week for a month (4 runs) | $64 |

A keyword without an AI Overview comes back as `no_answer`, so you can also track how often one appears.

## Used in the answer, or only listed?

The full tier splits the sources into the ones the text uses and the ones only found. Pass `tier="full"`. For Google's chat-style results, use [`google.ai_mode`](../platforms/google.ai_mode.md) at $0.0031.

More: [Google AI Overviews platform page](../platforms/google.ai_overview.md) · [Track brand mentions](track-brand-mentions.md)
