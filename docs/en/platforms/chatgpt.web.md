# ChatGPT website answers API (`chatgpt.web`)

AskCrawl asks your question on the ChatGPT website and returns the full answer text, its sources, each marked as used or only found, the searches the AI ran and product cards as JSON. $0.0018 per answer, $1.80 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("Which running shoes are best for flat feet?", "chatgpt.web", max_price="0.01", idempotency_key="chatgpt-web-1")
answer = next(a for a in run if a["engine"] == "chatgpt.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 12 sources shown:

```json
{
  "engine": "chatgpt.web",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "The best running shoes for flat feet are generally **stability running shoes with a wide, supportive base, comfortable cushioning, and enough room through the m…",
  "citations": [
    {
      "url": "https://www.runnersworld.com/gear/a25750345/running-shoes-flat-feet/",
      "title": "The 9 Best Running Shoes for Flat Feet in 2026",
      "site_name": "Shoes for Flat-Footed Runners",
      "cited": true
    },
    {
      "url": "https://runrepeat.com/guides/best-flat-feet-running-shoes",
      "title": "7 Best Running Shoes For Flat Feet in 2026",
      "site_name": "RunRepeat",
      "cited": true
    }
  ],
  "search_queries": [
    "best running shoes for flat feet stability shoes guide 2026"
  ],
  "products": [
    {
      "title": "ASICS GEL-KAYANO 33"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `entities` | Brands and products labelled by the platform, with their type | Skip one step of brand detection |
| `images` | Images in the answer and the pages they come from | See which images are used |
| `places` | Stores, restaurants and hotels the answer lists, with address, phone, rating, opening status and coordinates | Ask for the best places nearby and see whether your business is listed, and where |

## Price and time

- $0.0018 per answer on the basic tier, $0.00225 on the full tier with more fields. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 111 answers here.
- How long it takes: half within 37 s, 90% within 67 s.

## Options

- **Region**: 150 verified locations.
- **Screenshot**: `screenshot=True` (full tier), charged only when captured.

## Good for

- See whether a brand is mentioned
- See what the AI searched for
- See recommended products and sellers

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
