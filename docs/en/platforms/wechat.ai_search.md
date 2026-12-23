# WeChat AI Search answers API (`wechat.ai_search`)

AskCrawl asks your question on WeChat AI Search and returns the full answer text and its sources, each marked as used or only found as JSON. $0.2113 per answer, $211.30 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("预算 2000 元左右的扫地机器人买哪款？", "wechat.ai_search", max_price="0.43", idempotency_key="wechat-ai-search-1")
answer = next(a for a in run if a["engine"] == "wechat.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 14 sources shown:

```json
{
  "engine": "wechat.ai_search",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "2000元左右的预算，已经能买到各家品牌的**中高端主力机型**。选购时主要看两个核心差异：\n\n- **基站形态**：带“自动集尘”的基站通常较矮，适合塞进低矮缝隙；带“洗拖布/热水洗”的基站较高，但能免去手洗抹布的麻烦。\n- **防缠绕设计**：如果家里长发多或有宠物，优先选带**双机械臂贴边**或**主刷自动切割毛…",
  "citations": [
    {
      "url": "https://www.sohu.com/a/1088152237_122645061",
      "title": "扫地机器人真实评测:小米米家M40S双机械臂实测体验_储尘_地面_设计",
      "site_name": "搜狐网",
      "cited": true
    },
    {
      "url": "http://mp.weixin.qq.com/s?__biz=MzA4OTY1NjkxOQ==&mid=2247504398&idx=1&sn=76bc7816ab8f85ff613a4b40463e746e&chksm=91dd46a8bf6d36352981d225f1c2d2473d7b91dba63113e878bfc0a06ee3b90d543239bbc736#rd",
      "title": "2026年小米扫地机器人怎么选？5C、5、5Pro实测对比，差距到底在哪？",
      "site_name": "微信公众平台",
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

- $0.2113 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- How long it takes: half within about 9 min, 90% within about 43 min (8 runs on 2026-12-22).

## Options

- **Screenshot**: `screenshot=True`, charged only when captured.

## Good for

- See whether WeChat articles are used by WeChat's own AI
- See who gets recommended inside WeChat

## Same company, other surfaces

- [Tencent Yuanbao Web](yuanbao.web.md): website, $0.0191 per answer.
- [Tencent Yuanbao App](yuanbao.app.md): mobile app, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
