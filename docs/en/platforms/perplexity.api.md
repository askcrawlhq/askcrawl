# Perplexity Sonar API: answers and sources as JSON (`perplexity.api`)

AskCrawl asks your question on Perplexity Sonar API and returns the full answer text and its sources as JSON. $0.0092 per answer, $9.20 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "perplexity.api", max_price="0.02", idempotency_key="perplexity-api-1")
answer = next(a for a in run if a["engine"] == "perplexity.api")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "perplexity.api",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "**HubSpot CRM is the best default choice for most small businesses** because it is easy to use, offers a capable free plan, and combines contact management, sal…",
  "citations": [
    {
      "url": "https://www.pcmag.com/picks/the-best-small-business-crm-software",
      "title": "The Best Small Business CRM Software We've Tested for 2026"
    },
    {
      "url": "https://zapier.com/blog/best-crms-for-small-business/",
      "title": "The 11 Best CRMs for Small Business in 2026"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.0092 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 21 answers here.
- How long it takes: half within 4 s, 90% within 5 s.

## Good for

- Compare with the web version

## Same company, other surfaces

- [Perplexity website](perplexity.web.md): website, $0.0032 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
