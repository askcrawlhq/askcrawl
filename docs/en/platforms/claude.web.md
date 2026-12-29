# Claude website answers API (`claude.web`)

AskCrawl asks your question on the Claude website and returns the full answer text as JSON. Source list only, usage unknown · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0078` per answer, `$7.80` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "claude.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-12-22, text shortened, 2 of 5 sources shown:

```json
{
  "engine": "claude.web",
  "prompt": "What are the best noise cancelling headphones under $200?",
  "status": "answered",
  "text": "Based on current testing and reviews, here are some of the best noise cancelling headphones under $200:\n\n## Top Recommendations\n\n**Anker Soundcore Space Q45 Wir…",
  "citations": [
    {
      "position": 1,
      "url": "https://rtings.com/headphones/reviews/best/by-price/under-200",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.rtings.com/headphones/reviews/best/noise-cancelling-headphones-under-100",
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

- `$0.0078` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 25 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 42 s, 90% within 43 s (17 runs on 2026-12-22).

## Options

- **Location**: basic choose country `country`. Check `conditions.actual`. Leave unknown values blank.

## Good for

- See whether a brand is mentioned

## Same company, other surfaces

- [Claude API with web search](claude.api.md): official API, `$0.0189` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/claude-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-claude.web) · 2026-12-28 · [中文](../../zh/platforms/claude.web.md)
