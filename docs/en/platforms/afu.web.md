# Ant Afu website answers API (`afu.web`)

AskCrawl asks your question on the Ant Afu website and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0221 per answer, $22.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("扁平足适合穿什么跑步鞋？", "afu.web", max_price="0.05", idempotency_key="afu-web-1")
answer = next(a for a in run if a["engine"] == "afu.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 33 sources shown:

```json
{
  "engine": "afu.web",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "**结论先行**：扁平足并不等于“必须穿最强支撑的跑鞋”。选鞋的核心是**是否有症状、是否存在过度内旋相关不适或损伤史**，以及**穿着舒适度**。对多数有症状或存在明显过度内旋表现的跑者，优先考虑**稳定型或支撑型跑鞋**，必要时配合**带足弓支撑与内侧楔形结构的鞋垫**；若无症状，则以**舒适、合脚、轻量**为优先…",
  "citations": [
    {
      "url": "https://mdn.alipayobjects.com/medlib_data/afts/file/ucmPSKqgufQAAAAAgCAAAAgAnJhPAQFr",
      "title": "Design feature combinations effects of running shoe on plantar pressure during heel landing: A finite element analysis with Taguchi optimization approach",
      "site_name": "阿里云CDN",
      "cited": true
    },
    {
      "url": "https://www.clinicalkey.com/#!/content/journal/1-s2.0-S0966636225002334",
      "title": "Effects of foot orthoses on lower extremity joint kinematics and kinetics in runners with asymptomatic flatfeet: A systematic review and meta-analysis",
      "site_name": "ClinicalKey",
      "cited": true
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
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

## Price and time

- $0.0221 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 9 answers here.
- How long it takes: half within about 2 min, 90% within about 3 min.

## Options

- **Region**: 31 verified locations.
- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- Health questions

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
