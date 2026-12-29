# Baidu AI Search answers API (`baidu.ai_search`)

AskCrawl asks your question on Baidu AI Search and returns the full answer text as JSON. Citation flags · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.00625` per answer, `$6.25` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "baidu.ai_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 6 sources shown:

```json
{
  "engine": "baidu.ai_search",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "小户型选扫地机器人，重点看机身薄、转弯灵活、避障准、基站小，50-80㎡更推荐圆拖布水箱版扫地机，50㎡以下可考虑手持洗地机或无基站超薄款。\n\n怎么挑更适合小户型\n\n- 机身要薄：优先选厚度8cm左右、能钻进沙发底和床底的机型，避免边角扫不到。\n- 转弯要灵活：小户型家具密集，选转弯半径小、能绕桌椅腿穿行的型号，贴边覆…",
  "citations": [
    {
      "position": 1,
      "title": "扫地机器人推荐2026选购必看|科沃斯、石头、小米、追觅扫地机器人哪款好?",
      "site_name": "野树长生",
      "cited": true
    },
    {
      "position": 2,
      "title": "2026扫地机避坑指南:别被参数忽悠,6款闭眼入扫地机器人推荐!不踩坑",
      "site_name": "胖胖的茂哥",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `images` | Images in the answer and the pages they come from | See which images are used |
| `places` | Stores, restaurants and hotels the answer lists, with address, phone, rating, opening status and coordinates | Ask for nearby options, then check your store’s address and position in the list |
| `ads` | Ad position, advertiser, copy and extra links | See who advertises next to AI answers |
| `search_page` | Organic results, related searches and engine blocks from the same collection | Compare AI citations with organic rankings |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.00625` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 32 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 15 s, 90% within 60 s.

## Good for

- See the AI answer, organic rankings and ads together

## Same company, other surfaces

- [ERNIE (Wenxin) Web](ernie.web.md): website, `$0.0021` per answer.
- [ERNIE (Wenxin) Web (with screenshots)](ernie.web_screenshot.md): website, `$0.0191` per answer.
- [ERNIE (Wenxin) App](ernie.app.md): mobile app, `$0.0221` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/baidu-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-baidu.ai_search) · 2026-12-28 · [中文](../../zh/platforms/baidu.ai_search.md)
