# Xiaohongshu Diandian answers API (`xiaohongshu.diandian`)

AskCrawl asks your question on Xiaohongshu Diandian and returns the full answer text and its sources as JSON. $0.1057 per answer, $105.70 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("敏感肌用什么防晒霜比较好？", "xiaohongshu.diandian", max_price="0.22", idempotency_key="xiaohongshu-diandian-1")
answer = next(a for a in run if a["engine"] == "xiaohongshu.diandian")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer, text shortened, 2 of 30 sources shown:

```json
{
  "engine": "xiaohongshu.diandian",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒霜，关键是***成分温和、肤感舒适***。可以从防晒类型、成分和自身肤质几个方面来挑选。\n\n#### ✨ 先看懂怎么选\n\n-   **防晒类型：纯物理或物化结合**\n\n    纯物理防晒主要靠氧化锌、二氧化钛等成分在皮肤表面反射紫外线，不被皮肤吸收，刺激性更小，适合重度敏感肌或医美术后恢复期。 物化结合的防…",
  "citations": [
    {
      "url": "https://www.xiaohongshu.com/explore/6a4f0a7f00000000150276df",
      "title": "薇诺娜清透防晒乳 （空瓶）",
      "site_name": "小红书"
    },
    {
      "url": "https://www.xiaohongshu.com/explore/6a8431d6000000000502a51c",
      "site_name": "小红书"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `images` | Images in the answer and the pages they come from | See which images are used |

## Price and time

- $0.1057 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- How long it takes: half within 22 s, 90% within 32 s.

## Good for

- See which notes are used in answers

## Same company, other surfaces

- [Xiaohongshu Diandian Web](xiaohongshu.diandian_web.md): website, $0.2113 per answer.
- [Xiaohongshu Diandian App](xiaohongshu.diandian_app.md): mobile app, $0.2113 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
