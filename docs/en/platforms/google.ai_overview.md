# Google AI Overviews answers API (`google.ai_overview`)

AskCrawl asks your question on Google AI Overviews and returns the full answer text as JSON. Source list on basic, citation flags on full only · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0016` per answer, `$1.60` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "google.ai_overview")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 6 sources shown:

```json
{
  "engine": "google.ai_overview",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "The \"best\" CRM for a small business depends on your budget, team size, and sales workflow, with top contenders including **Zoho CRM**, **Bigin by Zoho**, **HubS…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.reddit.com/r/CRM/comments/1e5141p/best_and_inexpensive_crm_for_small_business",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.uschamber.com/co/start/strategy/low-cost-crm-tools",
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

- `$0.0016` per answer on the basic tier, `$0.0047` on the full tier ([field differences](../reference/README.md)). A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 125 basic answers without add-ons.
- Refusals and results without an overview (`no_answer`) are billed at the selected tier. Failed requests (`failed`) are free.
- How long it takes: half within 37 s, 90% within 57 s.

## Options

- **Location**: basic choose country `country` US states cities / full choose country `country`. Check `conditions.actual`. Leave unknown values blank.

## Good for

- Full tier: see organic rankings in the same result
- See who is recommended in each state or city

## Same company, other surfaces

- [Gemini website](gemini.web.md): website, `$0.00225` per answer.
- [Google AI Mode](google.ai_mode.md): website, `$0.0031` per answer.

Keep results from different surfaces separate.

[Worked example and output](../answers/ai-overview-citations-at-scale.md)

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/google-ai-overview/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-google.ai_overview) · 2026-12-28 · [中文](../../zh/platforms/google.ai_overview.md)
