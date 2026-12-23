# Baidu AI Search answers API (`baidu.ai_search`)

AskCrawl asks your question on Baidu AI Search and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.00625 per answer, $6.25 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "baidu.ai_search", max_price="0.02", idempotency_key="baidu-ai-search-1")
answer = next(a for a in run if a["engine"] == "baidu.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 6 sources shown:

```json
{
  "engine": "baidu.ai_search",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "小户型选扫地机器人，重点看机身薄、转弯灵活、避障准、基站小，50-80㎡更推荐圆拖布水箱版扫地机，50㎡以下可考虑手持洗地机或无基站超薄款。\n\n怎么挑更适合小户型\n\n- 机身要薄：优先选厚度8cm左右、能钻进沙发底和床底的机型，避免边角扫不到。\n- 转弯要灵活：小户型家具密集，选转弯半径小、能绕桌椅腿穿行的型号，贴边覆…",
  "citations": [
    {
      "url": "https://zhuanlan.zhihu.com/p/267934436/",
      "title": "扫地机器人推荐2026选购必看|科沃斯、石头、小米、追觅扫地机器人哪款好?",
      "site_name": "野树长生",
      "cited": true
    },
    {
      "url": "https://baijiahao.baidu.com/s?id=1866164499060849590&wfr=spider&for=pc",
      "title": "2026扫地机避坑指南:别被参数忽悠,6款闭眼入扫地机器人推荐!不踩坑",
      "site_name": "胖胖的茂哥",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `images` | Images in the answer and the pages they come from | See which images are used |
| `places` | Stores, restaurants and hotels the answer lists, with address, phone, rating, opening status and coordinates | Ask for the best places nearby and see whether your business is listed, and where |
| `ads` | Ad position, advertiser, copy and extra links | See who advertises next to AI answers |
| `search_page` | Organic results, related searches and engine blocks from the same collection | Compare AI citations with organic rankings |

## Price and time

- $0.00625 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 32 answers here.
- How long it takes: half within 15 s, 90% within 60 s.

## Good for

- See the AI answer, organic rankings and ads together

## Same company, other surfaces

- [ERNIE (Wenxin) Web](ernie.web.md): website, $0.0021 per answer.
- [ERNIE (Wenxin) Web (with screenshots)](ernie.web_screenshot.md): website, $0.0191 per answer.
- [ERNIE (Wenxin) App](ernie.app.md): mobile app, $0.0221 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
