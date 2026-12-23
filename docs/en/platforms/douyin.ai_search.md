# Douyin AI Search answers API (`douyin.ai_search`)

AskCrawl asks your question on Douyin AI Search and returns the full answer text as JSON. $0.0253 per answer, $25.30 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("敏感肌用什么防晒霜比较好？", "douyin.ai_search", max_price="0.06", idempotency_key="douyin-ai-search-1")
answer = next(a for a in run if a["engine"] == "douyin.ai_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened:

```json
{
  "engine": "douyin.ai_search",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒霜核心原则：优先选**纯物理防晒**（氧化锌/二氧化钛，温和不渗透）或**温和化学防晒**（大分子防晒剂），避开酒精、香精、色素、矿物油及高刺激防腐剂（如羟基苯甲酸酯），优先含修护成分（马齿苋、神经酰胺等）的产品，结合场景选防晒指数（日常SPF30-40/PA+++，户外SPF50+/PA++++）。  \n…"
}
```

| Field | What it is | Use it to |
|---|---|---|
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

## Price and time

- $0.0253 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 7 answers here.
- How long it takes: half within 65 s, 90% within 80 s.

## Options

- **Region**: 31 verified locations.
- **Thinking mode**: `thinking=True`, $0.0191 extra when it was used. It is what returns the searches the AI ran.
- **Screenshot**: `screenshot=True`, charged only when captured. It comes with the platform's own share link to that conversation.

## Good for

- See which videos are used in answers

## Same company, other surfaces

- [Doubao Web](doubao.web.md): website, $0.0191 per answer.
- [Doubao Web (signed out)](doubao.web_signed_out.md): website, $0.00625 per answer.
- [Doubao App](doubao.app.md): mobile app, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
