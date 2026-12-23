# Grok website answers API (`grok.web`)

AskCrawl asks your question on the Grok website and returns the full answer text, its sources and the searches the AI ran as JSON. $0.00435 per answer, $4.35 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "grok.web", max_price="0.01", idempotency_key="grok-web-1")
answer = next(a for a in run if a["engine"] == "grok.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 31 sources shown:

```json
{
  "engine": "grok.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "There is no single “best” CRM for every small business—it depends on your team size, budget, primary use case (pure sales pipeline vs. marketing + sales + servi…",
  "citations": [
    {
      "url": "https://www.thecrmforce.com/blog/best-crm-small-business-2026/",
      "title": "Best CRM for Small Business 2026: Ranked by Real Use Case - CRM Force"
    },
    {
      "url": "https://dev.saasworthy.com/list/crm-software-for-small-business?page=1",
      "title": "Best CRM Software for Small Business for 2026"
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
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `follow_ups` | Questions the AI suggests next | Grow your question list |

## Price and time

- $0.00435 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 45 answers here.
- How long it takes: half within 52 s, 90% within 64 s (10 runs on 2026-12-22).

## Options

- **Region**: 241 verified locations.

## Good for

- See what the AI searched for

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
