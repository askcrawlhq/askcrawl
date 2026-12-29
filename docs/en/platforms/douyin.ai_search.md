# Douyin AI Search answers API (`douyin.ai_search`)

AskCrawl asks your question on Douyin AI Search and returns the full answer text as JSON. Queries require thinking · optional screenshot. Basic: `$0.0253` per answer, `$25.30` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "douyin.ai_search")
print(answer["prompt"], answer["text"])
print(answer["search_queries"])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened:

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

- `$0.0253` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 7 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 65 s, 90% within 80 s.

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer. It is what returns the searches the AI ran.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0444` per result. This exceeds the trial limit per answer. Top up first.

## Same company, other surfaces

- [Doubao Web](doubao.web.md): website, `$0.0191` per answer.
- [Doubao Web (signed out)](doubao.web_signed_out.md): website, `$0.00625` per answer.
- [Doubao App](doubao.app.md): mobile app, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/douyin-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-douyin.ai_search) · 2026-12-28 · [中文](../../zh/platforms/douyin.ai_search.md)
