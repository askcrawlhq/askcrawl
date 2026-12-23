# Kimi App answers API (`kimi.app`)

AskCrawl asks your question on Kimi App and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("2026 年 12 月新上市的降噪耳机有哪些？", "kimi.app", max_price="0.04", idempotency_key="kimi-app-1")
answer = next(a for a in run if a["engine"] == "kimi.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 29 sources shown:

```json
{
  "engine": "kimi.app",
  "prompt": "2026 年 12 月新上市的降噪耳机有哪些？",
  "status": "answered",
  "text": "我来搜索2026年12月新上市的降噪耳机信息。\n\n根据搜索结果，2026年12月新上市的降噪耳机信息如下：\n\n## 2026年12月新上市的降噪耳机\n\n### 1. **Grado Signature S350**（12月即日上市）\n- **类型**：有线开放式头戴耳机\n- **价格**：695美元\n- **特点**：…",
  "citations": [
    {
      "url": "https://zhangdama.smzdm.com/top_chat/fb2edcd782f57e0ae810f408689db599/",
      "title": "耳机头戴式新品资讯",
      "site_name": "什么值得买",
      "cited": true
    },
    {
      "url": "http://www.cheari.com/npage.html?id=33232",
      "title": "降噪和音质都还不错的耳机有吗，2026年12月按275%和990kbps两条线核-环球家电网",
      "site_name": "环球家电网",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年12月 新上市 降噪耳机",
    "2026 December new noise cancelling headphones release"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within about 2 min, 90% within about 3 min (11 runs on 2026-12-22).

## Options

- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See whether a brand is mentioned
- Compare the app with the web version

## Same company, other surfaces

- [Kimi Web](kimi.web.md): website, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
