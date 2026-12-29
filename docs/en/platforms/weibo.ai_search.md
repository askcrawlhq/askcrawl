# Weibo AI Search answers API (`weibo.ai_search`)

AskCrawl asks your question on Weibo AI Search and returns the full answer text as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "weibo.ai_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 6 sources shown:

```json
{
  "engine": "weibo.ai_search",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足选跑鞋的核心是**优先选择支撑型（稳定系）跑鞋**，利用足弓处的硬支撑结构抑制跑步时的过度内旋。选购时可认准亚瑟士、索康尼、美津浓等设有专门支撑产品线的品牌，并根据体重与跑量选择次顶级或顶级支撑款。\n\n具体建议如下：\n\n- **鞋型选择**：扁平足跑步时脚掌易过度向内塌陷，应选足弓内侧有加硬支撑、鞋底抗扭转性好的…",
  "citations": [
    {
      "position": 1,
      "url": "https://weibo.com/detail/5366167531164862",
      "title": "筠连发布",
      "site_name": "微博",
      "cited": true
    },
    {
      "position": 2,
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
| `citations` | Sources and citation flags | Check URLs against the text |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 76 s, 90% within about 9 min (7 runs on 2026-12-22).

## Options

- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- Trending topics

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/weibo-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-weibo.ai_search) · 2026-12-28 · [中文](../../zh/platforms/weibo.ai_search.md)
