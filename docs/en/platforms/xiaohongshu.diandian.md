# Xiaohongshu Diandian answers API (`xiaohongshu.diandian`)

AskCrawl asks your question on Xiaohongshu Diandian and returns the full answer text as JSON. Source list only, usage unknown · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.1057` per answer, `$105.70` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "xiaohongshu.diandian")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer, text shortened, 2 of 30 sources shown:

```json
{
  "engine": "xiaohongshu.diandian",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒霜，关键是***成分温和、肤感舒适***。可以从防晒类型、成分和自身肤质几个方面来挑选。\n\n#### ✨ 先看懂怎么选\n\n-   **防晒类型：纯物理或物化结合**\n\n    纯物理防晒主要靠氧化锌、二氧化钛等成分在皮肤表面反射紫外线，不被皮肤吸收，刺激性更小，适合重度敏感肌或医美术后恢复期。 物化结合的防…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.xiaohongshu.com/explore/6a4f0a7f00000000150276df",
      "title": "薇诺娜清透防晒乳 （空瓶）",
      "site_name": "小红书",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.xiaohongshu.com/explore/6a8431d6000000000502a51c",
      "site_name": "小红书",
      "cited": null
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |
| `images` | Images in the answer and the pages they come from | See which images are used |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.1057` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. The basic price exceeds this limit. Top up before asking your own questions.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 22 s, 90% within 32 s.

## Options

- Read the platform link in `evidence.share_url`.

## Same company, other surfaces

- [Xiaohongshu Diandian Web](xiaohongshu.diandian_web.md): website, `$0.2113` per answer.
- [Xiaohongshu Diandian App](xiaohongshu.diandian_app.md): mobile app, `$0.2113` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/xiaohongshu-diandian/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-xiaohongshu.diandian) · 2026-12-28 · [中文](../../zh/platforms/xiaohongshu.diandian.md)
