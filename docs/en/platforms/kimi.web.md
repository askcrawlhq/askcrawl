# Kimi Web answers API (`kimi.web`)

AskCrawl asks your question on Kimi Web and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("2026 年 12 月新上市的降噪耳机有哪些？", "kimi.web", max_price="0.04", idempotency_key="kimi-web-1")
answer = next(a for a in run if a["engine"] == "kimi.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 26 sources shown:

```json
{
  "engine": "kimi.web",
  "prompt": "2026 年 12 月新上市的降噪耳机有哪些？",
  "status": "answered",
  "text": "我来帮你搜索2026年12月新上市的降噪耳机信息。\n\n根据搜索结果，2026年12月新上市或即将上市的降噪耳机信息如下：\n\n## 2026年12月新上市降噪耳机\n\n### 1. **Nothing Ear (note)** — 12月8日发布\n- 真无线降噪耳机，支持LDAC、空间音频和自适应ANC\n- 续航最长38小…",
  "citations": [
    {
      "url": "https://finance.yahoo.com/news/anker-innovations-unveils-next-generation-150000508.html",
      "title": "Anker Innovations Unveils Next-Generation Consumer Tech at MWC 2026",
      "site_name": "Yahoo Finance",
      "cited": true
    },
    {
      "url": "https://tech.yahoo.com/audio/articles/best-noise-canceling-headphones-2026-162309310.html",
      "title": "The Best New Noise-Canceling Headphones of 2026 (Updated)",
      "site_name": "Yahoo",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年12月 新上市 降噪耳机",
    "2026 December new noise cancelling headphones launch"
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
- How long it takes: half within about 2 min, 90% within about 2 min (43 runs on 2026-12-22).

## Options

- **Region**: 31 verified locations.
- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See whether a brand is mentioned
- Compare answers across provinces

## Same company, other surfaces

- [Kimi App](kimi.app.md): mobile app, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
