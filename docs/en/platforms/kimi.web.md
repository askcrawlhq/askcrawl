# Kimi Web answers API (`kimi.web`)

AskCrawl asks your question on Kimi Web and returns the full answer text as JSON. Citation flags · search queries available · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "kimi.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-12-22, text shortened, 2 of 26 sources shown:

```json
{
  "engine": "kimi.web",
  "prompt": "2026 年 12 月新上市的降噪耳机有哪些？",
  "status": "answered",
  "text": "我来帮你搜索2026年12月新上市的降噪耳机信息。\n\n根据搜索结果，2026年12月新上市或即将上市的降噪耳机信息如下：\n\n## 2026年12月新上市降噪耳机\n\n### 1. **Nothing Ear (note)** — 12月8日发布\n- 真无线降噪耳机，支持LDAC、空间音频和自适应ANC\n- 续航最长38小…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.canada.ca/en/canadian-heritage/corporate/accessibility/reports/progress-feedback-report-2026.html",
      "title": "Canadian Heritage (PCH) Accessibility Progress and Feedback Report 2026",
      "site_name": "加拿大政府官网",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://finance.yahoo.com/news/anker-innovations-unveils-next-generation-150000508.html",
      "title": "Anker Innovations Unveils Next-Generation Consumer Tech at MWC 2026",
      "site_name": "Yahoo Finance",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年12月 新上市 降噪耳机",
    "2026 December new noise cancelling headphones launch"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within about 2 min, 90% within about 2 min (43 runs on 2026-12-22).

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See whether a brand is mentioned
- Compare answers across provinces

## Same company, other surfaces

- [Kimi App](kimi.app.md): mobile app, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/kimi-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-kimi.web) · 2026-12-28 · [中文](../../zh/platforms/kimi.web.md)
