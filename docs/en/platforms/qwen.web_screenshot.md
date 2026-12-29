# Qwen Web (with screenshots) answers API (`qwen.web_screenshot`)

AskCrawl asks your question on Qwen Web (with screenshots) and returns the full answer text as JSON. Citation flags · search queries available · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "qwen.web_screenshot")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-12-22, text shortened, 2 of 7 sources shown:

```json
{
  "engine": "qwen.web_screenshot",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "在2000元左右的预算范围内，扫地机器人市场已经能够提供非常实用且功能相对全面的入门级产品。这个价位的机器通常具备基础的扫拖一体、激光导航和自动回充功能，非常适合中小户型或追求高性价比的家庭。\n\n结合最新的市场信息和评测数据，我为你整理了以下几款在2000元价位段值得考虑的机型，并分析了它们的优缺点，帮助你做出选择。\n…",
  "citations": [
    {
      "position": 1,
      "url": "https://elec.it168.com/a2026/1217/6965/000006965519.shtml",
      "title": "2026年扫地机器人怎么选:1799元米家5C对决3645元石头P20 Max,差的钱花在哪",
      "site_name": "IT168家电厨卫频道",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://news.pconline.com.cn/2130/21302952.html",
      "title": "?2026年扫地机器人排名与推荐：哪款口碑最好 全价位选购指南",
      "site_name": "太平洋科技",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年2000元左右扫地机器人推荐",
    "2026年2000元预算扫地机器人怎么选",
    "2026年2000元左右扫地机器人性价比排行"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 84 s, 90% within about 2 min (40 runs on 2026-12-22).

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- Use it when you need screenshots, provinces or thinking

## Same company, other surfaces

- [Qwen Web](qwen.web.md): website, `$0.00625` per answer.
- [Quark AI Search](quark.search.md): website, `$0.0191` per answer.
- [Quark Chat](quark.chat.md): website, `$0.0191` per answer.
- [Qwen App](qwen.app.md): mobile app, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/qwen-web-screenshot/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-qwen.web_screenshot) · 2026-12-28 · [中文](../../zh/platforms/qwen.web_screenshot.md)
