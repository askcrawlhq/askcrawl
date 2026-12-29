# ERNIE (Wenxin) Web answers API (`ernie.web`)

AskCrawl asks your question on ERNIE (Wenxin) Web and returns the full answer text as JSON. Source list only, usage unknown · search queries on full only · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0021` per answer, `$2.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "ernie.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 21 sources shown:

```json
{
  "engine": "ernie.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "**小户型首选科沃斯T80S**，8.6cm超薄机身能钻沙发床底，扫拖洗烘全自动，是50-80㎡最省心的选择。\n\n### 🏠 按面积分档推荐\n\n- **50㎡以下**：优先考虑手持洗地机，手动推一遍约10分钟，比扫地机更快更彻底。\n- **50-80㎡**：选**水箱版**扫地机，省下上下水套件费用约**500-800…",
  "citations": [
    {
      "position": 1,
      "cited": null
    },
    {
      "position": 2,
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

- `$0.0021` per answer on the basic tier, `$0.00625` on the full tier ([field differences](../reference/README.md)). A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 95 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 37 s, 90% within 44 s.

## Good for

- Full tier: see searches, follow-ups and products

## Same company, other surfaces

- [ERNIE (Wenxin) Web (with screenshots)](ernie.web_screenshot.md): website, `$0.0191` per answer.
- [Baidu AI Search](baidu.ai_search.md): website, `$0.00625` per answer.
- [ERNIE (Wenxin) App](ernie.app.md): mobile app, `$0.0221` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/ernie-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-ernie.web) · 2026-12-28 · [中文](../../zh/platforms/ernie.web.md)
