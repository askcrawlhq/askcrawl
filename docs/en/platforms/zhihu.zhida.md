# Zhihu Zhida answers API (`zhihu.zhida`)

AskCrawl asks your question on Zhihu Zhida and returns the full answer text as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.00765` per answer, `$7.65` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "zhihu.zhida")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 17 sources shown:

```json
{
  "engine": "zhihu.zhida",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "小户型选扫地机器人，核心痛点是**机身和基站占地、家具缝隙钻不进**，所以首选<mark>科沃斯mini</mark>——机身小巧灵活，同时保留了自动集尘、洗拖布、热风烘干的全能基站功能，是目前小户型场景适配度最高的选择之一。\n\n## 为什么小户型要“先看体积，再看功能”\n\n很多小户型用户踩坑的逻辑是反的：先被旗舰机型…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.zhihu.com/answer/2091942614190776901",
      "title": "小户型的扫地机器人该怎么选？",
      "site_name": "知乎",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://www.zhihu.com/answer/2102009764372821419",
      "title": "小户型的扫地机器人该怎么选？",
      "site_name": "知乎",
      "cited": false
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `follow_ups` | Questions the AI suggests next | Grow your question list |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.00765` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 26 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 10 s, 90% within 13 s (5 runs on 2026-12-22).

## Good for

- See the quoted source text
- Collect suggested follow-up questions

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/zhihu-zhida/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-zhihu.zhida) · 2026-12-28 · [中文](../../zh/platforms/zhihu.zhida.md)
