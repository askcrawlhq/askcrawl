# How do I get real ChatGPT web answers with citations, not the OpenAI API?

Use AskCrawl's `chatgpt.web`: it asks your question on the ChatGPT website and returns the full answer, every source marked as used or only found, the searches ChatGPT ran and any product cards, as JSON. $0.0018 per answer, $1.80 per 1,000, no monthly fee, and answers that are not collected are free. You don't need a ChatGPT account or a browser.

## Run it

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/
```

```python
from askcrawl import AskCrawl

client = AskCrawl()  # Reads ASKCRAWL_API_KEY.
run = client.ask_many("best project management software for a 10-person agency", "chatgpt.web",
                      max_price="0.01", idempotency_key="docs-chatgpt-1")
answer = run.answered[0]
print(answer["text"][:200])
for c in answer["citations"]:
    print("used " if c["cited"] else "found", c["url"])
print("searches:", answer["search_queries"])
print("cost $" + run.charged)
```

Output on December 23, 2026:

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

`used` means the source is behind the answer. `found` means ChatGPT came across it while searching and left it out. Count only the used ones as citations.

## What the OpenAI API gives you instead

The OpenAI API runs a model for your own product. It answers your API call, with your settings. `chatgpt.web` gives you what the ChatGPT website showed for the question. Pick the API to build a feature, and `chatgpt.web` to see what people are told about you.

## Many questions, many countries

- Pass a list of up to 100 prompts, and `samples=3` to ask each one three times.
- `country="GB"` asks from another country.
- `max_price` caps the whole run. If it could cost more, nothing is submitted.
- `run.to_csv("answers.csv")` writes one row per answer.

Already on the OpenAI SDK? Change the address: [OpenAI-compatible endpoint](openai-compatible-real-answers.md).

More: [ChatGPT platform page](../platforms/chatgpt.web.md) · [Track brand mentions](track-brand-mentions.md)
