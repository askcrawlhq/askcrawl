# DeepSeek API: answers and sources as JSON (`deepseek.api`)

AskCrawl asks your question on DeepSeek API and returns the full answer text as JSON. Citation flags · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0064` per answer, `$6.40` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "deepseek.api")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer, text shortened, 2 of 5 sources shown:

```json
{
  "engine": "deepseek.api",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "针对小户型空间紧凑、家具腿多、杂物零散的特点，选购扫地机器人时**机身体积和基站占地**往往比极致吸力更关键。综合目前市面上的产品，**科沃斯地宝 mini** 是针对性很强的选择；如果看重静音与稳定性，**石头 G20** 也值得考虑。\n\n### 🥇 首选：科沃斯地宝 mini（专为小户型/窄缝设计）\n这款机器在尺寸…",
  "citations": [
    {
      "position": 1,
      "url": "https://jd.zol.com.cn/1263/12636405_all.html#p12636405_param",
      "title": "科沃斯mini扫拖机器人蓝色款",
      "site_name": "中关村在线",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://jd.zol.com.cn/1263/12631212.html",
      "title": "蓝色款科沃斯地宝mini扫地机器人超值特惠",
      "site_name": "中关村在线",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年适合小户型的扫地机器人推荐"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `search_steps` | What each search asked and which pages it returned | Compare what was found with what was cited |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0064` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 31 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 6 s, 90% within 9 s.

## Options

- **Location**: basic city hint to the model only. Check `conditions.actual`. Leave unknown values blank.
- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used.

## Good for

- See what the AI searched, found and cited in each round

## Same company, other surfaces

- [DeepSeek Web](deepseek.web.md): website, `$0.0191` per answer.
- [DeepSeek App](deepseek.app.md): mobile app, `$0.0221` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/deepseek-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-deepseek.api) · 2026-12-28 · [中文](../../zh/platforms/deepseek.api.md)
