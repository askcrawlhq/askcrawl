# Kimi App answers API (`kimi.app`)

AskCrawl asks your question on Kimi App and returns the full answer text as JSON. Citation flags · search queries available · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "kimi.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-12-22, text shortened, 2 of 29 sources shown:

```json
{
  "engine": "kimi.app",
  "prompt": "2026 年 12 月新上市的降噪耳机有哪些？",
  "status": "answered",
  "text": "我来搜索2026年12月新上市的降噪耳机信息。\n\n根据搜索结果，2026年12月新上市的降噪耳机信息如下：\n\n## 2026年12月新上市的降噪耳机\n\n### 1. **Grado Signature S350**（12月即日上市）\n- **类型**：有线开放式头戴耳机\n- **价格**：695美元\n- **特点**：…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.gearpatrol.com/audio/best-new-noise-canceling-headphones-2026-december-update/",
      "title": "The Best New Noise-Canceling Headphones of 2026 (Updated)",
      "site_name": "Gear Patrol",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://sz.ifeng.com/c/8ysaRRij41x",
      "title": "一千块左右买什么降噪耳机好：2026年12月按到手价、降噪深度、单次续航与延迟这四项参数对照",
      "site_name": "凤凰网深圳",
      "cited": false
    }
  ],
  "search_queries": [
    "2026年12月 新上市 降噪耳机",
    "2026 December new noise cancelling headphones release"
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
- How long it takes: half within about 2 min, 90% within about 3 min (11 runs on 2026-12-22).

## Options

- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See whether a brand is mentioned
- Compare the app with the web version

## Same company, other surfaces

- [Kimi Web](kimi.web.md): website, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/kimi-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-kimi.app) · 2026-12-28 · [中文](../../zh/platforms/kimi.app.md)
