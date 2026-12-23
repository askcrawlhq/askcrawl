# Tencent Yuanbao App answers API (`yuanbao.app`)

AskCrawl asks your question on Tencent Yuanbao App and returns the full answer text, its sources, each marked as used or only found and product cards as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("500元以内的降噪耳机哪款值得买？", "yuanbao.app", max_price="0.04", idempotency_key="yuanbao-app-1")
answer = next(a for a in run if a["engine"] == "yuanbao.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 28 sources shown:

```json
{
  "engine": "yuanbao.app",
  "prompt": "500元以内的降噪耳机哪款值得买？",
  "status": "answered",
  "text": "500元内优先看**真无线入耳式**：地铁、公交的降噪上限更高。经常学习久坐，再考虑头戴式。\n\n按“便携通勤”和“久坐学习”两条路线选，下面四款都在预算内。\n\n## 一、地铁通勤、需要便携——真无线入耳式\n\n### 1. OPPO Enco Free4（通勤降噪首选）\n\n- **降噪与听感：** 自适应降噪对车厢低频有…",
  "citations": [
    {
      "url": "http://ningxiabao.com/a/202207/518537.html",
      "title": "闭眼买不亏 性价比最高的蓝牙耳机",
      "site_name": "宁夏宝",
      "cited": true
    },
    {
      "url": "http://mp.weixin.qq.com/s?src=11×tamp=1795971462&ver=7118&signature=tAqG-ep6408xOhTT7xuMVA5LdCkYpHJhfkq5ASloVXWvotD41w8T8Arteq7G9pWBxfcaKrviIsmXqhB-sPZRWubzGPRD8iKYJv9Lkvpweihm0uSsEJo5K8GWGvbmsR4r&new=1",
      "title": "500元选耳机:5款133到499,60dB降噪在档上",
      "site_name": "微信公众平台",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "OPPO Enco Free4",
      "price_text": "399",
      "seller": "OPPO京东自营旗舰店",
      "platform": "jd",
      "url": "https://item.jd.com/100266036816.html"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 63 s, 90% within 83 s.

## Options

- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- Compare the app with the web version

## Same company, other surfaces

- [Tencent Yuanbao Web](yuanbao.web.md): website, $0.0191 per answer.
- [WeChat AI Search](wechat.ai_search.md): mobile app, $0.2113 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
