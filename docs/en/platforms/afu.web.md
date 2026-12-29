# Ant Afu website answers API (`afu.web`)

AskCrawl asks your question on the Ant Afu website and returns the full answer text as JSON. Citation flags · search queries available · optional screenshot. Basic: `$0.0221` per answer, `$22.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "afu.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 33 sources shown:

```json
{
  "engine": "afu.web",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "**结论先行**：扁平足并不等于“必须穿最强支撑的跑鞋”。选鞋的核心是**是否有症状、是否存在过度内旋相关不适或损伤史**，以及**穿着舒适度**。对多数有症状或存在明显过度内旋表现的跑者，优先考虑**稳定型或支撑型跑鞋**，必要时配合**带足弓支撑与内侧楔形结构的鞋垫**；若无症状，则以**舒适、合脚、轻量**为优先…",
  "citations": [
    {
      "position": 1,
      "url": "https://pubmed.ncbi.nlm.nih.gov/35660425/",
      "title": "The effects of foot orthosis and low-dye tape on lower limb joint angles and moments during running in individuals with pes planus",
      "site_name": "PubMed",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://mdn.alipayobjects.com/medlib_data/afts/file/-7ULT4PbfdkAAAAAgCAAAAgAnJhPAQFr",
      "title": "Change of In-Shoe Plantar Pressure According to Types of Shoes (Flat Shoes, Running Shoes, and High Heels)",
      "site_name": "阿里云CDN",
      "cited": false
    }
  ],
  "search_queries": [
    "扁平足跑步鞋推荐 flat feet running shoes 2026",
    "扁平足跑鞋选择指南 overpronation running shoes选购",
    "扁平足运动鞋支撑型跑鞋 stability running shoes"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0221` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 9 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within about 2 min, 90% within about 3 min.

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0412` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- Health questions

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/afu-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-afu.web) · 2026-12-28 · [中文](../../zh/platforms/afu.web.md)
