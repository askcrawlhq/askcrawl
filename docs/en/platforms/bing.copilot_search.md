# Bing Copilot Search answers API (`bing.copilot_search`)

AskCrawl asks your question on Bing Copilot Search and returns the full answer text and its sources as JSON. $0.0013 per answer, $1.30 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "bing.copilot_search", max_price="0.01", idempotency_key="bing-copilot-search-1")
answer = next(a for a in run if a["engine"] == "bing.copilot_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer, text shortened, 2 of 7 sources shown:

```json
{
  "engine": "bing.copilot_search",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "The best overall CRM for most small businesses is Zoho CRM, thanks to its strong feature set, affordability, and integrations, but the ideal choice depends on w…",
  "citations": [
    {
      "url": "https://www.saasworthy.com/blog/best-crm-software-for-small-business",
      "title": "10 Best CRM Software for Small Businesses in 2026 - SaaSworthy"
    },
    {
      "url": "https://www.forbes.com/advisor/business/software/best-crm-small-business/",
      "title": "10 Best Small Business CRM Software Of 2026 - Forbes"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.0013 per answer on the basic tier, $0.0047 on the full tier with more fields. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 153 answers here.
- How long it takes: half within 11 s, 90% within 17 s.

## Options

- **Region**: 241 verified locations.
- **Screenshot**: `screenshot=True` (full tier), charged only when captured.

## Good for

- See which sites are cited
- Full tier: see who is cited in each country or US state

## Same company, other surfaces

- [Microsoft Copilot website](copilot.web.md): website, $0.00415 per answer.
- [Bing China AI Answers](bing_cn.ai_search.md): website, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
