# Quark Chat answers API (`quark.chat`)

AskCrawl asks your question on Quark Chat and returns the full answer text as JSON. Source list only, usage unknown · search queries available · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "quark.chat")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 8 sources shown:

```json
{
  "engine": "quark.chat",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "对于扁平足跑者来说，选对跑鞋的核心在于**“稳定支撑”**，而不是盲目追求“软弹”。扁平足在跑步落地时容易出现**过度内旋（足外翻）**，如果鞋子支撑不足，足弓会过度塌陷，长期下来容易引发足底筋膜炎、膝盖内侧疼痛甚至胫骨应力综合征。\n\n结合2026年最新的跑鞋科技和市场反馈，我为你整理了以下选购指南和具体鞋款推荐：\n\n…",
  "citations": [
    {
      "position": 1,
      "url": "https://health.people.com.cn/n1/2025/0327/c14739-40447808.html",
      "title": "跑步不将就 装备有讲究--健康·生活--人民网",
      "site_name": "人民网",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.toutiao.com/a7633334678988833320/",
      "title": "2026年慢跑鞋终极选购指南：这10双闭眼入不踩雷（附避雷攻略） - 今日头条",
      "site_name": "今日头条",
      "cited": null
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
| `citations` | Sources listed on basic | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 77 s, 90% within 96 s.

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See videos

## Same company, other surfaces

- [Qwen Web](qwen.web.md): website, `$0.00625` per answer.
- [Qwen Web (with screenshots)](qwen.web_screenshot.md): website, `$0.0191` per answer.
- [Quark AI Search](quark.search.md): website, `$0.0191` per answer.
- [Qwen App](qwen.app.md): mobile app, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/quark-chat/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-quark.chat) · 2026-12-28 · [中文](../../zh/platforms/quark.chat.md)
