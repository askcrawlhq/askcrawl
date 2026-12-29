# Quark AI Search answers API (`quark.search`)

AskCrawl asks your question on Quark AI Search and returns the full answer text as JSON. Citation flags · search queries available · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "quark.search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 17 sources shown:

```json
{
  "engine": "quark.search",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步时，足部容易过度向内翻转（过度内旋），因此适合选择**以支撑和稳定为核心**的跑鞋，而非一味追求柔软缓震的鞋款。\n\n以下是为扁平足选择跑步鞋的具体建议和推荐方向：\n\n### 核心选购要点\n\n*   **强支撑与稳定性**：这是首要考虑因素。应选择足弓内侧有承托设计、中底采用双密度材料（内侧更硬）或带有导轨、T…",
  "citations": [
    {
      "position": 1,
      "title": "扁平足穿运动跑鞋哪个牌子好-聚超值",
      "site_name": "太平洋聚超值",
      "cited": false
    },
    {
      "position": 2,
      "title": "扁平足跑鞋国货选品指南-百度",
      "site_name": "百度移动端",
      "cited": false
    }
  ],
  "search_queries": [
    "扁平足适合穿的跑步鞋",
    "扁平足跑步鞋推荐"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `images` | Images in the answer and the pages they come from | See which images are used |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 81 s, 90% within about 3 min.

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.
- Only the answer section is captured.

## Good for

- See cited sources

## Same company, other surfaces

- [Qwen Web](qwen.web.md): website, `$0.00625` per answer.
- [Qwen Web (with screenshots)](qwen.web_screenshot.md): website, `$0.0191` per answer.
- [Quark Chat](quark.chat.md): website, `$0.0191` per answer.
- [Qwen App](qwen.app.md): mobile app, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/quark-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-quark.search) · 2026-12-28 · [中文](../../zh/platforms/quark.search.md)
