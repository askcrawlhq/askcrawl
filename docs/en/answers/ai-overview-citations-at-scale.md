# How do I collect Google AI Overview citations at scale with an API?

For evidence of explicit citations, use AskCrawl’s `google.ai_overview` with `tier="full"` at `$0.0047` per result. Count only `cited: true`. A source marked `false` is listed only, and a missing or null flag leaves usage unknown even on full.

For a list of sources, basic costs `$0.0016` per result, `$1.60` per 1,000. The six US searches below use basic. They count listed domains and leave citation status unknown.

## Count listed domains on basic

**Maximum for 6 US keywords × 1 basic search is `$0.0096`.** Check your balance and the free quote. Type `yes` to submit. A changed total stops the script. Failed collections are free. Refusals and no-answer results are billed. Each answer including add-ons must stay within the [trial limit](https://www.askcrawl.com/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-ai-overview-citations-at-scale#topup) of `$0.03` when using trial credit.

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-ai-overview-citations-at-scale
```

```python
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
```

Output from December 23, 2026. Costs shown come from the API response. See your statement for final charges.

```text
6 of 6 queries had an AI Overview, cost $0.0096
6 youtube.com
2 reddit.com
2 my.clevelandclinic.org
1 trane.com
1 carrier.com
1 energysage.com
```

This counts listed source positions by host. Keep a domain-only result separate from a specific article URL. Multiple source positions can refer to one site.

## Going to thousands of keywords

One job takes up to 100 prompts and 500 answers, so split a long list into jobs and give each its own `idempotency_key`. If the script stops, run it again: finished jobs come back without a second charge.

The table assumes one request per keyword. These batches require paid credit. The minimum top-up is `$10`. Paid credit never expires. Ask for a new quote after changing the tier or batch size and set `max_price` for each job.

| Keywords | Basic | Full |
|--:|--:|--:|
| 1,000 | `$1.60` | `$4.70` |
| 10,000 | `$16` | `$47` |
| 10,000 every week for a month (4 runs) | `$64` | `$188` |

A search without an AI Overview returns `no_answer`. You still pay the selected rate, `$0.0016` on basic or `$0.0047` on full. A failed collection (`failed`) costs nothing.

## Used in the answer, or only listed?

Basic leaves citation status unknown. On the full tier, `cited: true` means explicitly cited, `false` means listed only and `null` or a missing flag means unknown. Pass `tier="full"` for `$0.0047` per result. For Google's chat-style results, use [`google.ai_mode`](../platforms/google.ai_mode.md) at `$0.0031`.

Check the [basic sample](https://www.askcrawl.com/samples/google.ai_overview.json) against the [full sample](https://www.askcrawl.com/samples/google.ai_overview.full.json). On December 28, 2026 the saved basic answer listed six sources with unknown usage. Four of the six full-tier sources had explicit flags set to true. Use these to check parsing, not to estimate a citation rate.

More: [Google AI Overviews platform page](../platforms/google.ai_overview.md) · [Track brand mentions](track-brand-mentions.md)
