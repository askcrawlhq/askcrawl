# Xiaohongshu Diandian App answers API (`xiaohongshu.diandian_app`)

AskCrawl asks your question on Xiaohongshu Diandian App and returns the full answer text as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.2113` per answer, `$211.30` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "xiaohongshu.diandian_app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 16 sources shown:

```json
{
  "engine": "xiaohongshu.diandian_app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒，核心就一个原则：​***​先看成分温和度，再看肤感，最后才看防晒力​***​。以下按\"被多人验证不过敏 + 日常好用\"两个维度筛选，给你按场景分好。\n\n#### ☁️ 日常通勤首选\n\n​**​<u>薇诺娜清透防晒乳</u>​**​——国内敏感肌圈公认的\"安全牌\"。纯化学防晒但用的都是大分子、低渗透的防晒剂…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.xiaohongshu.com/explore/6a2e880300000000080275c8",
      "title": "防晒篇｜敏感肌的防晒日常",
      "site_name": "小红书",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://www.xiaohongshu.com/explore/6ad032c6000000000a01f281",
      "title": "4只自用高频防晒霜｜只写真实感受✨",
      "site_name": "小红书",
      "cited": false
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.2113` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. The basic price exceeds this limit. Top up before asking your own questions.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within about 4 min, 90% within about 5 min.

## Options

- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.2304` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- Compare the app with the API results

## Same company, other surfaces

- [Xiaohongshu Diandian](xiaohongshu.diandian.md): platform, `$0.1057` per answer.
- [Xiaohongshu Diandian Web](xiaohongshu.diandian_web.md): website, `$0.2113` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/xiaohongshu-diandian-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-xiaohongshu.diandian_app) · 2026-12-28 · [中文](../../zh/platforms/xiaohongshu.diandian_app.md)
