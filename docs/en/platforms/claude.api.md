# Claude API with web search: answers and sources as JSON (`claude.api`)

AskCrawl asks your question on Claude API with web search and returns the full answer text as JSON. Citation flags · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0189` per answer, `$18.90` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "claude.api")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "claude.api",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "I'll look up current recommendations to give you an up-to-date answer.There's no single best CRM for everyone, but several options come up consistently in 2026 …",
  "citations": [
    {
      "position": 1,
      "url": "https://www.techradar.com/uk/news/software/-devices-based-around-software-we-can-t-control-it-s-terrifying-1206500",
      "title": "Best small business CRM of 2026",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://ones.com/blog/top-10-crm-software-picks-for-small-business-2026/",
      "title": "Top 10 CRM Software Picks for Small Business [2026]",
      "cited": true
    }
  ],
  "search_queries": [
    "best CRM software for small businesses 2026"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0189` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 7 s, 90% within 8 s.

## Good for

- Compare Claude’s search terms with the original prompt
- Group URLs by `cited` before exporting the sources Claude used

## Same company, other surfaces

- [Claude website](claude.web.md): website, `$0.0078` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/claude-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-claude.api) · 2026-12-28 · [中文](../../zh/platforms/claude.api.md)
