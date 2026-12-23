# Zhihu Zhida answers API (`zhihu.zhida`)

AskCrawl asks your question on Zhihu Zhida and returns the full answer text and its sources, each marked as used or only found as JSON. $0.00765 per answer, $7.65 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "zhihu.zhida", max_price="0.02", idempotency_key="zhihu-zhida-1")
answer = next(a for a in run if a["engine"] == "zhihu.zhida")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 17 sources shown:

```json
{
  "engine": "zhihu.zhida",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "小户型选扫地机器人，核心痛点是**机身和基站占地、家具缝隙钻不进**，所以首选<mark>科沃斯mini</mark>——机身小巧灵活，同时保留了自动集尘、洗拖布、热风烘干的全能基站功能，是目前小户型场景适配度最高的选择之一。\n\n## 为什么小户型要“先看体积，再看功能”\n\n很多小户型用户踩坑的逻辑是反的：先被旗舰机型…",
  "citations": [
    {
      "url": "https://www.zhihu.com/answer/2026632976755094903",
      "title": "市面上的扫地机器人哪款更适合小户型？",
      "site_name": "知乎",
      "cited": true
    },
    {
      "url": "https://zhuanlan.zhihu.com/p/504267054",
      "title": "2026年扫地机器人推荐，全价位20＋款扫地机器人强强对比！(石头/科沃斯/追觅/云鲸/米家/美的哪个品牌的扫地机器人性价比高？)",
      "site_name": "知乎",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `follow_ups` | Questions the AI suggests next | Grow your question list |

## Price and time

- $0.00765 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 26 answers here.
- How long it takes: half within 10 s, 90% within 13 s (5 runs on 2026-12-22).

## Good for

- See the quoted source text
- Collect suggested follow-up questions

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
