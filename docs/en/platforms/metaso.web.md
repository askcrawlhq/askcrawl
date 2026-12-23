# Metaso website answers API (`metaso.web`)

AskCrawl asks your question on the Metaso website and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0634 per answer, $63.40 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "metaso.web", max_price="0.13", idempotency_key="metaso-web-1")
answer = next(a for a in run if a["engine"] == "metaso.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 12 sources shown:

```json
{
  "engine": "metaso.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "我来帮您搜索适合小户型的扫地机器人推荐。让我先搜索相关信息。\n\n根据搜索结果，我为您整理了适合小户型扫地机器人的推荐。以下信息基于多份产品推荐与评测。\n\n## 小户型扫地机器人推荐\n\n我找到了几款专门为小户型设计的机型，按定位梳理如下：\n\n### 🥇 首推：科沃斯地宝 mini\n这是多份2025年度评测一致推荐的\"年度…",
  "citations": [
    {
      "url": "http://k.sina.com.cn/article_1747383115_6826f34b02002uw0c.html",
      "title": "2025年度推荐产品：年度小户型全能扫地机器人科沃斯地宝 mini",
      "site_name": "sina",
      "cited": true
    },
    {
      "url": "https://view.inews.qq.com/a/20251212A0705K00",
      "title": "2025年度推荐产品",
      "site_name": "tencent_news",
      "cited": true
    }
  ],
  "search_queries": [
    "适合小户型的扫地机器人推荐2025"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `search_steps` | What each search asked and which pages it returned | Compare what was found with what was cited |

## Price and time

- $0.0634 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- How long it takes: half within 19 s, 90% within 35 s.

## Options

- **Thinking mode**: `thinking=True`, free.

## Good for

- See the pages each search returned

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
