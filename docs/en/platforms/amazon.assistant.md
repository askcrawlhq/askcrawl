# Amazon Rufus / Alexa for Shopping answers API (`amazon.assistant`)

AskCrawl asks your question on Amazon Rufus / Alexa for Shopping and returns the full answer text and product cards as JSON. $0.0113 per answer, $11.30 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("Which running shoes are best for flat feet?", "amazon.assistant", max_price="0.03", idempotency_key="amazon-assistant-1")
answer = next(a for a in run if a["engine"] == "amazon.assistant")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer, text shortened:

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

- $0.0113 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 17 answers here.
- How long it takes: half within about 5 min, 90% within about 32 min.

## Options

- **Region**: 10 verified locations.

## Good for

- See recommended ASINs and why
- See follow-up questions

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
