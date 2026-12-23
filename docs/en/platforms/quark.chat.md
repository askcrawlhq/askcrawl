# Quark Chat answers API (`quark.chat`)

AskCrawl asks your question on Quark Chat and returns the full answer text, its sources and the searches the AI ran as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("扁平足适合穿什么跑步鞋？", "quark.chat", max_price="0.04", idempotency_key="quark-chat-1")
answer = next(a for a in run if a["engine"] == "quark.chat")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 8 sources shown:

```json
{
  "engine": "quark.chat",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "对于扁平足跑者来说，选对跑鞋的核心在于**“稳定支撑”**，而不是盲目追求“软弹”。扁平足在跑步落地时容易出现**过度内旋（足外翻）**，如果鞋子支撑不足，足弓会过度塌陷，长期下来容易引发足底筋膜炎、膝盖内侧疼痛甚至胫骨应力综合征。\n\n结合2026年最新的跑鞋科技和市场反馈，我为你整理了以下选购指南和具体鞋款推荐：\n\n…",
  "citations": [
    {
      "url": "https://health.people.com.cn/n1/2025/0327/c14739-40447808.html",
      "title": "跑步不将就 装备有讲究--健康·生活--人民网",
      "site_name": "人民网"
    },
    {
      "url": "https://www.toutiao.com/a7633334678988833320/",
      "title": "2026年慢跑鞋终极选购指南：这10双闭眼入不踩雷（附避雷攻略） - 今日头条",
      "site_name": "今日头条"
    }
  ],
  "search_queries": [
    "扁平足跑步鞋选购指南 支撑稳定",
    "扁平足跑步鞋品牌推荐"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 77 s, 90% within 96 s.

## Options

- **Region**: 31 verified locations.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See videos

## Same company, other surfaces

- [Qwen Web](qwen.web.md): website, $0.00625 per answer.
- [Qwen Web (with screenshots)](qwen.web_screenshot.md): website, $0.0191 per answer.
- [Quark AI Search](quark.search.md): website, $0.0191 per answer.
- [Qwen App](qwen.app.md): mobile app, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
