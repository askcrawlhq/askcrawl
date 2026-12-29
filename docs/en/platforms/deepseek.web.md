# DeepSeek Web answers API (`deepseek.web`)

AskCrawl asks your question on DeepSeek Web and returns the full answer text as JSON. Citation flags · queries require thinking · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "deepseek.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-12-22, text shortened, 2 of 21 sources shown:

```json
{
  "engine": "deepseek.web",
  "prompt": "家用净水器怎么选，推荐哪几款？",
  "status": "answered",
  "text": "选家用净水器，核心是先根据水质和需求确定技术路线（RO反渗透或超滤），再结合通量、水效和长期换芯成本来筛选具体型号。对于大多数以“龙头水直饮”为目标的家庭，**RO反渗透净水器是更稳妥的选择**。\n\n### 📝 先搞懂这几点，不容易选错\n\n**1. 技术路线：RO反渗透 vs. 超滤**\n这是最根本的分岔口，决定了你能…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.cqc.com.cn/www/col696/599357.html#1",
      "title": "如何选购净水机",
      "site_name": "中国质量认证中心",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://wap.yesky.com/dh/332/327332.shtml#1",
      "title": "净水器真的是“水老虎”吗？兼顾纯净与省水的净水器怎么选 - 净水器真的是“水老虎”吗？兼顾纯净与省水的净水器怎么选",
      "site_name": "天极网",
      "cited": true
    }
  ],
  "search_queries": [
    "家用净水器 选购指南 关键参数",
    "家用净水器 品牌排名 口碑 2026",
    "家用净水器 推荐 高性价比 2026"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `reasoning` | The reasoning the platform displays | See how the AI compares brands |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 89 s, 90% within about 2 min (40 runs on 2026-12-22).

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer. It is what returns the searches the AI ran.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See the answer people get on the website
- Compare answers across provinces

## Same company, other surfaces

- [DeepSeek API](deepseek.api.md): official API, `$0.0064` per answer.
- [DeepSeek App](deepseek.app.md): mobile app, `$0.0221` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/deepseek-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-deepseek.web) · 2026-12-28 · [中文](../../zh/platforms/deepseek.web.md)
