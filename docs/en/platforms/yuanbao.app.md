# Tencent Yuanbao App answers API (`yuanbao.app`)

AskCrawl asks your question on Tencent Yuanbao App and returns the full answer text and product cards as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "yuanbao.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 28 sources shown:

```json
{
  "engine": "yuanbao.app",
  "prompt": "500元以内的降噪耳机哪款值得买？",
  "status": "answered",
  "text": "500元内优先看**真无线入耳式**：地铁、公交的降噪上限更高。经常学习久坐，再考虑头戴式。\n\n按“便携通勤”和“久坐学习”两条路线选，下面四款都在预算内。\n\n## 一、地铁通勤、需要便携——真无线入耳式\n\n### 1. OPPO Enco Free4（通勤降噪首选）\n\n- **降噪与听感：** 自适应降噪对车厢低频有…",
  "citations": [
    {
      "position": 1,
      "title": "500元选耳机:334元的Enco Free4比想象中能打",
      "site_name": "微信公众平台",
      "cited": false
    },
    {
      "position": 2,
      "title": "闭眼买不亏 性价比最高的蓝牙耳机",
      "site_name": "宁夏宝",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "OPPO Enco Free4",
      "price_text": "399",
      "seller": "OPPO京东自营旗舰店",
      "platform": "jd"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 63 s, 90% within 83 s.

## Options

- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer.
- **Screenshot**: Basic tier. Use `screenshot=True` to request Yuanbao’s official share image and link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- Compare the app with the web version

## Same company, other surfaces

- [Tencent Yuanbao Web](yuanbao.web.md): website, `$0.0191` per answer.
- [WeChat AI Search](wechat.ai_search.md): mobile app, `$0.2113` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/yuanbao-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-yuanbao.app) · 2026-12-28 · [中文](../../zh/platforms/yuanbao.app.md)
