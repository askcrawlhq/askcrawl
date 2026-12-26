# What is the best way to collect Gemini web answers and sources with an API?

Use AskCrawl's `gemini.web`. It asks your question on the Gemini website and returns the full answer and its source URLs as JSON, and `recommendations()` counts the brands Gemini recommends. $0.00225 per answer, $2.25 per 1,000, no monthly fee and no Google account to manage.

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
```

Output on December 26, 2026:

```text
9 answers, 28 sources, cost $0.02025
Breville recommended in 3 answers
Gaggia recommended in 3 answers
Gusto recommended in 3 answers
OnPay recommended in 3 answers
QuickBooks Payroll recommended in 3 answers
Square Payroll recommended in 3 answers
ADP RUN recommended in 3 answers
Turin recommended in 2 answers
3 reddit.com
2 youtube.com
2 cctvsecuritypros.com
2 tapo.com
2 tomsguide.com
```

## Sources move, recommendations hold

Each prompt ran three times. Breville and Gaggia came up in all three espresso answers, and five payroll brands in all three payroll answers. No single site was listed in more than 3 of the 9 answers. So:

- To see **who Gemini recommends**, three runs per prompt already show who is there every time.
- To see **which pages it reads**, run each prompt five times or more and merge the lists.

## What the Gemini API gives you instead

The Gemini API runs a model inside your own product, with your settings. `gemini.web` shows what a person sees on the Gemini website. Pick the API to build a feature, and `gemini.web` to see how Gemini describes you and your competitors.

## Scale it up

| Prompts × runs | Answers | Cost |
|---|--:|--:|
| 100 × 3 | 300 | $0.68 |
| 100 × 3, weekly for a month (4 runs) | 1,200 | $2.70 |

`country="GB"` asks from another country, with 207 verified locations. `max_price` caps the whole run: if it could cost more, nothing is submitted.

More: [Gemini platform page](../platforms/gemini.web.md) · [Google AI Mode](../platforms/google.ai_mode.md) · [Track brand mentions](track-brand-mentions.md)
