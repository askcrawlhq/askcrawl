# Bing Copilot Search answers API (`bing.copilot_search`)

AskCrawl asks your question on Bing Copilot Search and returns the full answer text as JSON. Source list on basic, citation flags on full only · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · screenshots on full only. Basic: `$0.0013` per answer, `$1.30` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "bing.copilot_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer, text shortened, 2 of 7 sources shown:

```json
{
  "engine": "bing.copilot_search",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "The best overall CRM for most small businesses is Zoho CRM, thanks to its strong feature set, affordability, and integrations, but the ideal choice depends on w…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.saasworthy.com/blog/best-crm-software-for-small-business",
      "title": "10 Best CRM Software for Small Businesses in 2026 - SaaSworthy",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.forbes.com/advisor/business/software/best-crm-small-business/",
      "title": "10 Best Small Business CRM Software Of 2026 - Forbes",
      "cited": null
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |

Only full provides flags. Usage on basic is unknown. Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0013` per answer on the basic tier, `$0.0047` on the full tier ([field differences](../reference/README.md)). A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 153 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 11 s, 90% within 17 s.

## Options

- **Location**: basic fixed country US / full choose country `country` US states. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Full tier only (`tier="full"`). Use `screenshot=True` to request a screenshot. Add `$0.0005` only if captured. With no other add-ons, the maximum is `$0.0052` per result.

## Same company, other surfaces

- [Microsoft Copilot website](copilot.web.md): website, `$0.00415` per answer.
- [Bing China AI Answers](bing_cn.ai_search.md): website, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/bing-copilot-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-bing.copilot_search) · 2026-12-28 · [中文](../../zh/platforms/bing.copilot_search.md)
