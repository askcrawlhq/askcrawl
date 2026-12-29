# Doubao App answers API (`doubao.app`)

AskCrawl asks your question on Doubao App and returns the full answer text and product cards as JSON. Citation flags · search queries available · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "doubao.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "doubao.app",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步，首选**稳定支撑型跑鞋**，内侧带硬质支撑、后跟包裹牢固，能防止足弓塌陷、纠正足外翻，避免膝盖和足底受伤。\n\n### 一、选购要点\n1. 中底内侧有凸起支撑，顶住足弓不塌陷\n2. 后跟港宝要硬，跑步不晃脚踝\n3. 鞋楦偏宽，扁平足大多脚偏宽，不容易挤脚趾\n\n### 二、三款高性价比选择\n#### 1. 李宁…",
  "citations": [
    {
      "position": 1,
      "title": "7双稳定支撑跑鞋推荐 #跑步 #跑鞋 #跑鞋推荐 #稳定支撑 #鞋狗的日常",
      "site_name": "抖音",
      "cited": false
    },
    {
      "position": 2,
      "title": "扁平足&足外翻｜稳定支撑跑鞋选购攻略 如果你跟我一样是扁平足/低足弓，跑步还足外翻，这篇请收好👇\n\n跑了上百场马拉松、越野赛没受伤，除了力量训练，稳定支撑跑鞋是我穿最多的。下面6双亲测无广，对力线引导",
      "site_name": "抖音",
      "cited": false
    }
  ],
  "search_queries": [
    "扁平足适合的跑步鞋推荐",
    "扁平足跑鞋选购要点",
    "扁平足跑步鞋"
  ],
  "products": [
    {
      "title": "李宁烈骏9 ESSENTIAL男子跑鞋｜跑步鞋轻量回弹耐久运动鞋ARZV015",
      "price_text": "2??",
      "seller": "李宁旗舰店",
      "platform": "douyin"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |
| `live_rooms` | Live rooms with account, products and sales text | See whether live selling is recommended |
| `local_deals` | Stores in the answer with price per person, review count, packages and prices | See whether your store is recommended and with which package |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 72 s, 90% within about 3 min.

## Options

- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See live rooms and the products they sell
- See Douyin products and local deals

## Same company, other surfaces

- [Doubao Web](doubao.web.md): website, `$0.0191` per answer.
- [Doubao Web (signed out)](doubao.web_signed_out.md): website, `$0.00625` per answer.
- [Douyin AI Search](douyin.ai_search.md): website, `$0.0253` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/doubao-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-doubao.app) · 2026-12-28 · [中文](../../zh/platforms/doubao.app.md)
