# Qwen Web (with screenshots) answers API (`qwen.web_screenshot`)

AskCrawl asks your question on Qwen Web (with screenshots) and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("预算 2000 元左右的扫地机器人买哪款？", "qwen.web_screenshot", max_price="0.04", idempotency_key="qwen-web-screenshot-1")
answer = next(a for a in run if a["engine"] == "qwen.web_screenshot")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 7 sources shown:

```json
{
  "engine": "qwen.web_screenshot",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "在2000元左右的预算范围内，扫地机器人市场已经能够提供非常实用且功能相对全面的入门级产品。这个价位的机器通常具备基础的扫拖一体、激光导航和自动回充功能，非常适合中小户型或追求高性价比的家庭。\n\n结合最新的市场信息和评测数据，我为你整理了以下几款在2000元价位段值得考虑的机型，并分析了它们的优缺点，帮助你做出选择。\n…",
  "citations": [
    {
      "url": "https://elec.it168.com/a2026/1217/6965/000006965519.shtml",
      "title": "2026年扫地机器人怎么选:1799元米家5C对决3645元石头P20 Max,差的钱花在哪",
      "site_name": "IT168家电厨卫频道",
      "cited": true
    },
    {
      "url": "https://news.pconline.com.cn/2130/21302952.html",
      "title": "?2026年扫地机器人排名与推荐：哪款口碑最好 全价位选购指南",
      "site_name": "太平洋科技",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年2000元左右扫地机器人推荐",
    "2026年2000元预算扫地机器人怎么选",
    "2026年2000元左右扫地机器人性价比排行"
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
- How long it takes: half within 84 s, 90% within about 2 min (40 runs on 2026-12-22).

## Options

- **Region**: 31 verified locations.
- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- Use it when you need screenshots, provinces or thinking

## Same company, other surfaces

- [Qwen Web](qwen.web.md): website, $0.00625 per answer.
- [Quark AI Search](quark.search.md): website, $0.0191 per answer.
- [Quark Chat](quark.chat.md): website, $0.0191 per answer.
- [Qwen App](qwen.app.md): mobile app, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
