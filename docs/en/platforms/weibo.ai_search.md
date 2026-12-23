# Weibo AI Search answers API (`weibo.ai_search`)

AskCrawl asks your question on Weibo AI Search and returns the full answer text and its sources, each marked as used or only found as JSON. $0.0191 per answer, $19.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("扁平足适合穿什么跑步鞋？", "weibo.ai_search", max_price="0.04", idempotency_key="weibo-ai-search-1")
answer = next(a for a in run if a["engine"] == "weibo.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 6 sources shown:

```json
{
  "engine": "weibo.ai_search",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足选跑鞋的核心是**优先选择支撑型（稳定系）跑鞋**，利用足弓处的硬支撑结构抑制跑步时的过度内旋。选购时可认准亚瑟士、索康尼、美津浓等设有专门支撑产品线的品牌，并根据体重与跑量选择次顶级或顶级支撑款。\n\n具体建议如下：\n\n- **鞋型选择**：扁平足跑步时脚掌易过度向内塌陷，应选足弓内侧有加硬支撑、鞋底抗扭转性好的…",
  "citations": [
    {
      "url": "https://weibo.com/detail/5366167531164862",
      "title": "筠连发布",
      "site_name": "微博",
      "cited": true
    },
    {
      "url": "https://weibo.com/detail/5342039977756591",
      "title": "运动分子",
      "site_name": "微博",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

## Price and time

- $0.0191 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 76 s, 90% within about 9 min (7 runs on 2026-12-22).

## Options

- **Screenshot**: `screenshot=True`, charged only when captured.

## Good for

- Trending topics

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
