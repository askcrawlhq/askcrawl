# Perplexity Sonar API: answers and sources as JSON (`perplexity.api`)

AskCrawl asks your question on Perplexity Sonar API and returns the full answer text as JSON. Source list only, usage unknown · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0092` per answer, `$9.20` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "perplexity.api")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "perplexity.api",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "**HubSpot CRM is the best default choice for most small businesses** because it is easy to use, offers a capable free plan, and combines contact management, sal…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.pcmag.com/picks/the-best-small-business-crm-software",
      "title": "The Best Small Business CRM Software We've Tested for 2026",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://zapier.com/blog/best-crms-for-small-business/",
      "title": "The 11 Best CRMs for Small Business in 2026",
      "cited": null
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.0092` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 21 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 4 s, 90% within 5 s.

## Good for

- Compare with the web version

## Same company, other surfaces

- [Perplexity website](perplexity.web.md): website, `$0.0032` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/perplexity-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-perplexity.api) · 2026-12-28 · [中文](../../zh/platforms/perplexity.api.md)
