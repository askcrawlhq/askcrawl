# How can I export Gemini website answers and their source URLs as JSON?

Use AskCrawl's `gemini.web`. It asks your question on the Gemini website and returns the full answer and its source URLs as JSON, and `recommendations()` counts the brands Gemini recommends. `$0.00225` per answer, `$2.25` per 1,000, no monthly fee and no Google account to manage.

## Run it

**Maximum for 3 US prompts × 3 samples is `$0.02025`.** Check your balance and the free quote. Type `yes` to submit. A changed total stops the script. Failed collections are free. Refusals and no-answer results are billed. Each answer including add-ons must stay within the [trial limit](https://www.askcrawl.com/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-gemini-web-answers-api#topup) of `$0.03` when using trial credit.

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-gemini-web-answers-api
```

```python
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
```

Example output. The cost below is an estimate using basic rates on December 27, 2026. Your run prints the amount returned by the API.

```text
9 answers, 28 sources, estimated cost $0.02025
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

## Comparing recommendations and sources

In this example, each question has three answers. Breville and Gaggia came up in all three espresso answers, and five payroll brands in all three payroll answers. No single site was listed in more than 3 of the 9 answers. So:

- To see **who Gemini recommends**, use three runs per prompt as a first check. Report 3/3 for that batch. For a longer-term estimate, repeat the same prompts and location across time windows and report the denominator and uncertainty.
- To check **which pages it cites**, merge the lists by prompt and URL. Count explicit citations separately and check how many new pages each repeat adds.

## What the Gemini API gives you instead

The Gemini API runs a model inside your own product, with your settings. `gemini.web` shows what a person sees on the Gemini website. Pick the API to build a feature, and `gemini.web` to see how Gemini describes you and your competitors.

## Scale it up

These batches require paid credit. The minimum top-up is `$10`. Paid credit never expires. Quote the larger request and confirm the new `max_price` before submitting. Use a new request ID for each run.

| Prompts × runs | Answers | Cost |
|---|--:|--:|
| 100 × 3 | 300 | `$0.675` |
| 100 × 3, weekly for a month (4 runs) | 1,200 | `$2.70` |

`country="GB"` asks from another country, with 207 verified locations. `max_price` caps the whole run: if it could cost more, nothing is submitted.

More: [Gemini platform page](../platforms/gemini.web.md) · [Google AI Mode](../platforms/google.ai_mode.md) · [Track brand mentions](track-brand-mentions.md)
