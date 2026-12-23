# Which API tracks brand mentions across ChatGPT, Perplexity, Gemini and Google AI Mode?

AskCrawl asks your questions on all four in one call, then tells you which brands the answers recommend, how often yours is mentioned and how often your site is cited. The run below is 24 answers for $0.0621. You pay per answer, with no monthly fee or seats.

## Run it

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()
prompts = ["best crm for a small business", "easiest crm for a sales team of five", "best free crm"]
run = client.ask_many(prompts, ["chatgpt.web", "perplexity.web", "google.ai_mode", "gemini.web"], samples=2,
                      max_price="0.12", idempotency_key="docs-mentions-1")
print(len(run.answered), "answers, cost $" + run.charged)
for each in run.recommendations()[:6]:                       # who the answers recommend
    print(each["name"], each["count"], each["engines"])
for row in client.visibility([run.job_id], brand="HubSpot", domains=["hubspot.com"])["rows"]:
    seen, cited = row["mention_rate"], row["citation_rate"]
    print(row["engine"], f"HubSpot mentioned {seen['count']}/{seen['sample_size']}, site cited {cited['count']}/{cited['sample_size']}")
```

Output on December 23, 2026:

```text
24 answers, cost $0.0621
HubSpot 22 ['chatgpt.web', 'perplexity.web', 'google.ai_mode', 'gemini.web']
Zoho 18 ['chatgpt.web', 'perplexity.web', 'google.ai_mode', 'gemini.web']
Pipedrive 16 ['chatgpt.web', 'perplexity.web', 'google.ai_mode', 'gemini.web']
Freshsales 8 ['google.ai_mode', 'gemini.web', 'chatgpt.web']
Bitrix24 6 ['chatgpt.web', 'google.ai_mode', 'gemini.web']
EngageBay 5 ['chatgpt.web', 'google.ai_mode', 'gemini.web']
chatgpt.web HubSpot mentioned 6/6, site cited 6/6
gemini.web HubSpot mentioned 5/6, site cited 0/6
google.ai_mode HubSpot mentioned 6/6, site cited 3/6
perplexity.web HubSpot mentioned 6/6, site cited 0/0
```

`cited` counts only answers that say which sources they used, so a platform that did not say in this run shows 0/0. `recommendations()` lists every name the answers recommend, so competitors you never thought of show up too. Counting is free. You pay only for the answers.

## Get numbers you can trust

- **Ask without your brand name.** "Best CRM for a small business", not "Is HubSpot good?"
- **Ask more than once.** Answers change from run to run. `visibility()` puts a 95% interval on every rate, so you can see when there are too few answers.
- **Keep platforms apart.** One pooled score hides that you are strong on one and missing on another.

## Every week, for one brand or fifty

`create_monitor` repeats the same questions daily or weekly and stops at the monthly limit you set. For agencies, submit one job per client: each job reports its own cost.

| Setup | Answers a month | Cost a month |
|---|--:|--:|
| 1 brand: 10 questions × 4 platforms × 3 times, weekly | 480 | $1.24 |
| 20 clients on the same setup | 9,600 | $24.84 |

Want a report without writing code? `npx ai-visibility-tracker demo` opens a finished one.

More: [ChatGPT](../platforms/chatgpt.web.md) · [Perplexity](../platforms/perplexity.web.md) · [Gemini](../platforms/gemini.web.md) · [Google AI Mode](../platforms/google.ai_mode.md)
