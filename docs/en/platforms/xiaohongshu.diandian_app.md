# Xiaohongshu Diandian App answers API (`xiaohongshu.diandian_app`)

AskCrawl asks your question on Xiaohongshu Diandian App and returns the full answer text and its sources, each marked as used or only found as JSON. $0.2113 per answer, $211.30 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("敏感肌用什么防晒霜比较好？", "xiaohongshu.diandian_app", max_price="0.43", idempotency_key="xiaohongshu-diandian-app-1")
answer = next(a for a in run if a["engine"] == "xiaohongshu.diandian_app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 16 sources shown:

```json
{
  "engine": "xiaohongshu.diandian_app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒，核心就一个原则：​***​先看成分温和度，再看肤感，最后才看防晒力​***​。以下按\"被多人验证不过敏 + 日常好用\"两个维度筛选，给你按场景分好。\n\n#### ☁️ 日常通勤首选\n\n​**​<u>薇诺娜清透防晒乳</u>​**​——国内敏感肌圈公认的\"安全牌\"。纯化学防晒但用的都是大分子、低渗透的防晒剂…",
  "citations": [
    {
      "url": "https://www.xiaohongshu.com/explore/69b77d810000000023005770",
      "title": "薇诺娜清透防晒乳",
      "site_name": "小红书",
      "cited": true
    },
    {
      "url": "https://www.xiaohongshu.com/explore/69e1f4b3000000001d01873b",
      "title": "薇诺娜防晒成分解析:这防晒真的温和吗？",
      "site_name": "小红书",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.2113 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- How long it takes: half within about 4 min, 90% within about 5 min.

## Options

- **Screenshot**: `screenshot=True`, charged only when captured.

## Good for

- Compare the app with the API results

## Same company, other surfaces

- [Xiaohongshu Diandian](xiaohongshu.diandian.md): platform, $0.1057 per answer.
- [Xiaohongshu Diandian Web](xiaohongshu.diandian_web.md): website, $0.2113 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
