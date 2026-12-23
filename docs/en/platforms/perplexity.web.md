# Perplexity website answers API (`perplexity.web`)

AskCrawl asks your question on the Perplexity website and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0032 per answer, $3.20 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "perplexity.web", max_price="0.01", idempotency_key="perplexity-web-1")
answer = next(a for a in run if a["engine"] == "perplexity.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "perplexity.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "For most small businesses, HubSpot CRM is a strong all-around choice because it’s easy to adopt, has a useful free plan, and covers contact and sales-pipeline m…",
  "citations": [
    {
      "url": "https://toolrankers.com/best/crm-software/",
      "title": "Best CRM for Small Businesses (2026) | ToolRankers",
      "cited": true
    },
    {
      "url": "https://fitsmallbusiness.com/best-crm-for-small-business/",
      "title": "9 Best CRM for Small Bus…",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `follow_ups` | Questions the AI suggests next | Grow your question list |

## Price and time

- $0.0032 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 62 answers here.
- How long it takes: half within 48 s, 90% within about 2 min.

## Options

- **Region**: 241 verified locations.

## Good for

- See which sites are cited
- Collect suggested follow-up questions

## Same company, other surfaces

- [Perplexity Sonar API](perplexity.api.md): official API, $0.0092 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
