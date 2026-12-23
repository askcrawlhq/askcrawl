# Tencent Yuanbao Web answers API (`yuanbao.web`)

AskCrawl asks your question on Tencent Yuanbao Web and returns the full answer text, its sources, each marked as used or only found and product cards as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("扁平足适合穿什么跑步鞋？", "yuanbao.web", max_price="0.04", idempotency_key="yuanbao-web-1")
answer = next(a for a in run if a["engine"] == "yuanbao.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 32 sources shown:

```json
{
  "engine": "yuanbao.web",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步时容易**过度内旋**（脚踝向内塌），选跑鞋的核心是**支撑稳、后跟牢、鞋底不塌**。优先选带有内侧高密度支撑的稳定型跑鞋，避开一踩就陷的纯软底鞋。按日常慢跑和长距离训练为你挑选了几款口碑不错的代表款：\n\n## 一、日常慢跑与入门\n\n### 1. 索康尼 GUIDE 向导 17（首选，性价比高）\n\n- **支…",
  "citations": [
    {
      "url": "https://bhca.org.cn/home/news/new?id=1521",
      "title": "选对鞋,走稳路:高弓足与扁平足的鞋具科学选择指南",
      "site_name": "北京保护健康协会官网",
      "cited": true
    },
    {
      "url": "https://m.39.net/bj/a_8030510.html",
      "title": "平足选鞋有讲究!到底要穿什么跑鞋才合适",
      "site_name": "39健康网",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "SAUCONY GUIDE 向导 17",
      "price_text": "511",
      "seller": "Saucony官方奥莱旗舰店",
      "platform": "jd",
      "url": "https://item.jd.com/10232052851230.html"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within about 2 min, 90% within about 4 min.

## Options

- **Region**: 31 verified locations.
- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See recommended products
- See cited sources and videos

## Same company, other surfaces

- [Tencent Yuanbao App](yuanbao.app.md): mobile app, $0.0191 per answer.
- [WeChat AI Search](wechat.ai_search.md): mobile app, $0.2113 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
