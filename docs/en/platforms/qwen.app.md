# Qwen App answers API (`qwen.app`)

AskCrawl asks your question on Qwen App and returns the full answer text and product cards as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("敏感肌用什么防晒霜比较好？", "qwen.app", max_price="0.04", idempotency_key="qwen-app-1")
answer = next(a for a in run if a["engine"] == "qwen.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened:

```json
{
  "engine": "qwen.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌挑防晒，核心就一条：**先看防晒剂类型，再看成分表干不干净**。我先帮你查一下现在在售的靠谱款。\n\n\n敏感肌挑防晒，逻辑其实很窄，抓住这几点基本不会踩雷：\n\n- **防晒剂类型是第一位**：认准**氧化锌、二氧化钛**这类纯物理防晒剂，它们只在皮肤表面成膜反射紫外线、不被吸收，是皮肤科公认的敏感肌、医美术后首选；…",
  "products": [
    {
      "title": "芳珂防紫外线防晒霜孕妇可用",
      "price_text": "115.5",
      "seller": "万宁官方海外旗舰店",
      "platform": "taobao",
      "url": "http://a.m.taobao.com/i668973062457.htm?&ttid=201200%40qwen_iphone_10.4.0&sid=57c34c780597c88cd337678900ba633e"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 96 s, 90% within about 6 min.

## Options

- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See Taobao products

## Same company, other surfaces

- [Qwen Web](qwen.web.md): website, $0.00625 per answer.
- [Qwen Web (with screenshots)](qwen.web_screenshot.md): website, $0.0191 per answer.
- [Quark AI Search](quark.search.md): website, $0.0191 per answer.
- [Quark Chat](quark.chat.md): website, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
