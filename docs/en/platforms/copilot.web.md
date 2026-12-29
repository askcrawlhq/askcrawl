# Microsoft Copilot website answers API (`copilot.web`)

AskCrawl asks your question on the Microsoft Copilot website and returns the full answer text as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.00415` per answer, `$4.15` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "copilot.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 5 sources shown:

```json
{
  "engine": "copilot.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "There isn't one single \"best\" CRM for every small business. The right choice depends on your budget, team size, sales process, and growth plans.\n\nHere are the o…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.eamped.com/best-crm-software-small-business-2026/",
      "title": "Best CRM Software for Small Business 2026: 6 Top Picks Compared - eAmped",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://www.capterra.com/small-business-crm-software/",
      "title": "Best Small Business CRM Software 2026 | Capterra",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.00415` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 48 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 30 s, 90% within 84 s.

## Options

- **Location**: basic choose country `country`. Check `conditions.actual`. Leave unknown values blank.

## Good for

- See whether a brand is mentioned

## Same company, other surfaces

- [Bing Copilot Search](bing.copilot_search.md): website, `$0.0013` per answer.
- [Bing China AI Answers](bing_cn.ai_search.md): website, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/copilot-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-copilot.web) · 2026-12-28 · [中文](../../zh/platforms/copilot.web.md)
