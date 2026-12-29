# WeChat AI Search answers API (`wechat.ai_search`)

AskCrawl asks your question on WeChat AI Search and returns the full answer text as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.2113` per answer, `$211.30` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "wechat.ai_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-12-22, text shortened, 2 of 14 sources shown:

```json
{
  "engine": "wechat.ai_search",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "2000元左右的预算，已经能买到各家品牌的**中高端主力机型**。选购时主要看两个核心差异：\n\n- **基站形态**：带“自动集尘”的基站通常较矮，适合塞进低矮缝隙；带“洗拖布/热水洗”的基站较高，但能免去手洗抹布的麻烦。\n- **防缠绕设计**：如果家里长发多或有宠物，优先选带**双机械臂贴边**或**主刷自动切割毛…",
  "citations": [
    {
      "position": 1,
      "title": "扫地机器人真实评测:小米米家M40S双机械臂实测体验_储尘_地面_设计",
      "site_name": "搜狐网",
      "cited": true
    },
    {
      "position": 2,
      "title": "2026年小米扫地机器人怎么选？5C、5、5Pro实测对比，差距到底在哪？",
      "site_name": "微信公众平台",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `follow_ups` | Questions the AI suggests next | Grow your question list |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.2113` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. The basic price exceeds this limit. Top up before asking your own questions.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within about 9 min, 90% within about 43 min (8 runs on 2026-12-22).

## Options

- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.2304` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See whether WeChat articles are used by WeChat's own AI
- See who gets recommended inside WeChat

## Same company, other surfaces

- [Tencent Yuanbao Web](yuanbao.web.md): website, `$0.0191` per answer.
- [Tencent Yuanbao App](yuanbao.app.md): mobile app, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/wechat-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-wechat.ai_search) · 2026-12-28 · [中文](../../zh/platforms/wechat.ai_search.md)
