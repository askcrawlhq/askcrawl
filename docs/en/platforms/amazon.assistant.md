# Amazon Rufus / Alexa for Shopping answers API (`amazon.assistant`)

AskCrawl asks your question on Amazon Rufus / Alexa for Shopping and returns the full answer text and product cards as JSON. For search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0113` per answer, `$11.30` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "amazon.assistant")
print(answer["prompt"], answer["text"])
print([p.get("title") for p in answer["products"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer, text shortened:

```json
{
  "engine": "amazon.assistant",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "For flat feet, reviewers and a podiatrist-written guide most often point to stability shoes. These have guide rails or a guidance system that limits inward roll…",
  "products": [
    {
      "title": "Brooks Women's Adrenaline GTS 25 Running Shoe",
      "platform": "amazon",
      "url": "https://www.amazon.com/dp/B0DM36SKZG"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |

## Price and time

- `$0.0113` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 17 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within about 5 min; supports completion webhooks.

## Options

- **Location**: basic choose country `country`. Check `conditions.actual`. Leave unknown values blank.

## Good for

- See recommended ASINs and why
- See follow-up questions

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/amazon-assistant/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-amazon.assistant) · 2026-12-28 · [中文](../../zh/platforms/amazon.assistant.md)
