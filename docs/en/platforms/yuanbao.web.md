# Tencent Yuanbao Web answers API (`yuanbao.web`)

AskCrawl asks your question on Tencent Yuanbao Web and returns the full answer text and product cards as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "yuanbao.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 32 sources shown:

```json
{
  "engine": "yuanbao.web",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步时容易**过度内旋**（脚踝向内塌），选跑鞋的核心是**支撑稳、后跟牢、鞋底不塌**。优先选带有内侧高密度支撑的稳定型跑鞋，避开一踩就陷的纯软底鞋。按日常慢跑和长距离训练为你挑选了几款口碑不错的代表款：\n\n## 一、日常慢跑与入门\n\n### 1. 索康尼 GUIDE 向导 17（首选，性价比高）\n\n- **支…",
  "citations": [
    {
      "position": 1,
      "title": "根据足弓选跑鞋",
      "site_name": "人民网",
      "cited": false
    },
    {
      "position": 2,
      "title": "选对鞋,走稳路:高弓足与扁平足的鞋具科学选择指南",
      "site_name": "北京保护健康协会官网",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "SAUCONY GUIDE 向导 17",
      "price_text": "511",
      "seller": "Saucony官方奥莱旗舰店",
      "platform": "jd"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within about 2 min, 90% within about 4 min.

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See recommended products
- See cited sources and videos

## Same company, other surfaces

- [Tencent Yuanbao App](yuanbao.app.md): mobile app, `$0.0191` per answer.
- [WeChat AI Search](wechat.ai_search.md): mobile app, `$0.2113` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/yuanbao-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-yuanbao.web) · 2026-12-28 · [中文](../../zh/platforms/yuanbao.web.md)
