# How do I get real ChatGPT web answers with citations, not the OpenAI API?

Use AskCrawl's `chatgpt.web`: it asks your question on the ChatGPT website and returns the full answer, sources with citation flags (true for explicit citations, false for listings, null for unknown), the searches ChatGPT ran and any product cards, as JSON. `$0.0018` per answer, `$1.80` per 1,000, no monthly fee, and answers that are not collected are free. You don't need a ChatGPT account or a browser.

## Run it

**Maximum for 1 prompt on ChatGPT web is `$0.0018`.** Check your balance and the free quote. Type `yes` to submit. A changed total stops the script. Failed collections are free. Refusals and no-answer results are billed. Each answer including add-ons must stay within the [trial limit](https://www.askcrawl.com/pricing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-real-chatgpt-answers-with-citations#topup) of `$0.03` when using trial credit.

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-real-chatgpt-answers-with-citations
```

```python
from askcrawl import AskCrawl

client = AskCrawl()  # Reads ASKCRAWL_API_KEY.
job = dict(prompts=["best project management software for a 10-person agency"],
           engines=["chatgpt.web"])
price = client.quote(**job)["max_charge"]
print("Maximum in USD", price)
if price != "0.0018" or input("Check the quote and balance. Type yes to submit: ") != "yes":
    raise SystemExit("Nothing submitted")
run = client.ask_many(**job, max_price="0.0018", idempotency_key="docs-chatgpt-1")
if not run.answered:
    raise SystemExit("Check the job status and charges before requesting another answer.")
answer = run.answered[0]
print(answer["text"][:200])
for c in answer["citations"] or []:
    print({True: "used ", False: "found"}.get(c.get("cited"), "unknown"), c["url"])
print("searches:", answer["search_queries"])
print("cost $" + run.charged)
```

Output from December 23, 2026. Costs shown come from the API response. See your statement for final charges.

```text
For a **10-person agency**, I'd prioritize project management software that handles more than internal task lists. You want something that gives you:

- **Client project visibility:** See every client
used  https://www.teamwork.com/pricing/
used  https://clickup.com/pricing
used  https://asana.com/pricing?locale=en
used  https://monday.com/pricing
used  https://www.teamwork.com/teams/agencies/
used  https://www.teamwork.com/product/
found https://www.teamwork.com/pricing/?…
found https://www.teamwork.com/pricing/?…
found https://clickup.com/faqs
found https://clickup.com/pricing?…
found https://asana.com/pricing?…
found https://support.teamwork.com/projects/subscription/compare-teamwork-plans
found https://management.org/software/project-management-software-for-marketing-teams
found https://www.thecollaborativeorganization.com/blog/best-creative-project-management-software-for-small-teams
searches: ['best project management software for small creative marketing agency 10 users Teamwork ClickUp Asana Monday 2026 pricing features', 'official Teamwork.com pricing agency time tracking workload profitability 2026',……
cost $0.0018
```

`used` means the source is behind the answer. `found` means listed only. `unknown` means the citation status was unavailable. Count only the used ones as citations.

## What the OpenAI API gives you instead

The OpenAI API runs a model for your own product. It answers your API call, with your settings. `chatgpt.web` gives you what the ChatGPT website showed for the question. Pick the API to build a feature, and `chatgpt.web` to see what people are told about you.

## Many questions, many countries

- Pass a list of up to 100 prompts, and `samples=3` to ask each one three times.
- `country="GB"` asks from another country.
- `max_price` caps the whole run. If it could cost more, nothing is submitted.
- `run.to_csv("answers.csv")` writes one row per answer.

Already on the OpenAI SDK? Change the address: [OpenAI-compatible endpoint](openai-compatible-real-answers.md).

More: [ChatGPT platform page](../platforms/chatgpt.web.md) · [Track brand mentions](track-brand-mentions.md)
