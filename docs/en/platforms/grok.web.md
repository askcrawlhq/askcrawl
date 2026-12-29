# Grok website answers API (`grok.web`)

AskCrawl asks your question on the Grok website and returns the full answer text as JSON. Source list only, usage unknown · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.00435` per answer, `$4.35` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "grok.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 31 sources shown:

```json
{
  "engine": "grok.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "There is no single “best” CRM for every small business—it depends on your team size, budget, primary use case (pure sales pipeline vs. marketing + sales + servi…",
  "citations": [
    {
      "position": 1,
      "title": "Best CRM for Small Business 2026: Ranked by Real Use Case - CRM Force",
      "cited": null
    },
    {
      "position": 2,
      "title": "Best CRM Software for Small Business for 2026",
      "cited": null
    }
  ],
  "search_queries": [
    "best CRM software for small businesses 2026",
    "best CRM for small business comparison HubSpot Zoho Pipedrive Salesforce",
    "HubSpot CRM vs Zoho CRM vs Pipedrive for small businesses"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `follow_ups` | Questions the AI suggests next | Grow your question list |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.00435` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 45 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 52 s, 90% within 64 s (10 runs on 2026-12-22).

## Options

- **Location**: basic choose country `country`. Check `conditions.actual`. Leave unknown values blank.

## Good for

- Compare Grok’s search terms with the follow-up questions it suggests

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/grok-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-grok.web) · 2026-12-28 · [中文](../../zh/platforms/grok.web.md)
