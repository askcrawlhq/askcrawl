# Doubao App answers API (`doubao.app`)

AskCrawl asks your question on Doubao App and returns the full answer text, its sources, each marked as used or only found, the searches the AI ran and product cards as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("扁平足适合穿什么跑步鞋？", "doubao.app", max_price="0.04", idempotency_key="doubao-app-1")
answer = next(a for a in run if a["engine"] == "doubao.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "doubao.app",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步，首选**稳定支撑型跑鞋**，内侧带硬质支撑、后跟包裹牢固，能防止足弓塌陷、纠正足外翻，避免膝盖和足底受伤。\n\n### 一、选购要点\n1. 中底内侧有凸起支撑，顶住足弓不塌陷\n2. 后跟港宝要硬，跑步不晃脚踝\n3. 鞋楦偏宽，扁平足大多脚偏宽，不容易挤脚趾\n\n### 二、三款高性价比选择\n#### 1. 李宁…",
  "citations": [
    {
      "url": "https://www.iesdouyin.com/share/video/7668997790520986899",
      "title": "7双稳定支撑跑鞋推荐 #跑步 #跑鞋 #跑鞋推荐 #稳定支撑 #鞋狗的日常",
      "site_name": "抖音",
      "cited": false
    },
    {
      "url": "https://www.iesdouyin.com/share/video/7648423686107027290",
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
      "platform": "douyin",
      "url": "https://haohuo.jinritemai.com/ecommerce/trade/detail/index.html?id=3805547494264406080&origin_type=604"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |
| `live_rooms` | Live rooms with account, products and sales text | See whether live selling is recommended |
| `local_deals` | Stores in the answer with price per person, review count, packages and prices | See whether your store is recommended and with which package |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 72 s, 90% within about 3 min.

## Options

- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See live rooms and the products they sell
- See Douyin products and local deals

## Same company, other surfaces

- [Doubao Web](doubao.web.md): website, $0.0191 per answer.
- [Doubao Web (signed out)](doubao.web_signed_out.md): website, $0.00625 per answer.
- [Douyin AI Search](douyin.ai_search.md): website, $0.0253 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
