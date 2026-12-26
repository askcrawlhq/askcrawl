# How can I export the sources Perplexity and Google AI Mode cite for a list of keywords via API?

Send the keywords to AskCrawl with `["perplexity.web", "google.ai_mode"]`. It asks each one on both websites and returns every source with its title, URL and whether the answer used it, ready to write to CSV. $0.0032 per Perplexity answer and $0.0031 per AI Mode answer.

## Run it

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/
```

```python
import csv
from collections import defaultdict
from urllib.parse import urlsplit

from askcrawl import AskCrawl

client = AskCrawl()
keywords = ["best password manager for families", "how to insulate an attic", "email marketing software for nonprofits",
            "is oat milk healthier than cow milk", "best time to buy plane tickets"]
run = client.ask_many(keywords, ["perplexity.web", "google.ai_mode"], country="US",
                      max_price="0.06", idempotency_key="docs-export-sources-1")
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
```

Output on December 26, 2026:

```text
10 answers, 66 source rows, cost $0.0315
best password manager for families | Perplexity 10 sites, AI Mode 2 sites, both ['security.org']
how to insulate an attic | Perplexity 7 sites, AI Mode 2 sites, both ['energystar.gov']
email marketing software for nonprofits | Perplexity 10 sites, AI Mode 2 sites, both ['campaigner.com']
is oat milk healthier than cow milk | Perplexity 9 sites, AI Mode 3 sites, both ['harvardhealth.org']
best time to buy plane tickets | Perplexity 10 sites, AI Mode 7 sites, both ['forbes.com']
```

`sources.csv` has one row per source: keyword, engine, title, URL and `used_in_answer`.

## Read the two engines separately

- **Perplexity listed 50 sources and used 20 of them.** Filter on `used_in_answer` before you count citations.
- **AI Mode listed 16, and all 16 were used.** Its list is shorter and every row counts.
- **They agreed on one site per keyword.** For "how to insulate an attic" that was energystar.gov. A site both engines list is the first one to read.

## Cost for a keyword list

| Keywords | Both engines, once | Both engines, three times |
|--:|--:|--:|
| 100 | $0.63 | $1.89 |
| 1,000 | $6.30 | $18.90 |

One job takes up to 100 keywords and 500 answers. Give each job its own `idempotency_key`; if the script stops, run it again and finished jobs come back without a second charge.

## Find your own pages in the export

`client.check_citations([run.job_id], ["https://www.example.com/your-page"])` tells you which answers used that page. It is free.

More: [Perplexity](../platforms/perplexity.web.md) · [Google AI Mode](../platforms/google.ai_mode.md) · [AI Overview citations at scale](ai-overview-citations-at-scale.md)
