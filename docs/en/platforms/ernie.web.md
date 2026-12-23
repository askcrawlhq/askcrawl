# ERNIE (Wenxin) Web answers API (`ernie.web`)

AskCrawl asks your question on ERNIE (Wenxin) Web and returns the full answer text and its sources as JSON. $0.0021 per answer, $2.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "ernie.web", max_price="0.01", idempotency_key="ernie-web-1")
answer = next(a for a in run if a["engine"] == "ernie.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 21 sources shown:

```json
{
  "engine": "ernie.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "**小户型首选科沃斯T80S**，8.6cm超薄机身能钻沙发床底，扫拖洗烘全自动，是50-80㎡最省心的选择。\n\n### 🏠 按面积分档推荐\n\n- **50㎡以下**：优先考虑手持洗地机，手动推一遍约10分钟，比扫地机更快更彻底。\n- **50-80㎡**：选**水箱版**扫地机，省下上下水套件费用约**500-800…",
  "citations": [
    {
      "url": "https://k.sina.cn/article_7880068963_1d5b04f6306801c9tm.html"
    },
    {
      "url": "https://baijiahao.baidu.com/s?id=1877111551923625306&wfr=spider&for=pc"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.0021 per answer on the basic tier, $0.00625 on the full tier with more fields. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 95 answers here.
- How long it takes: half within 37 s, 90% within 44 s.

## Good for

- See cited sources
- Full tier: see searches, follow-ups and products

## Same company, other surfaces

- [ERNIE (Wenxin) Web (with screenshots)](ernie.web_screenshot.md): website, $0.0191 per answer.
- [Baidu AI Search](baidu.ai_search.md): website, $0.00625 per answer.
- [ERNIE (Wenxin) App](ernie.app.md): mobile app, $0.0221 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
