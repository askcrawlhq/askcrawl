# Google AI Mode answers API (`google.ai_mode`)

AskCrawl asks your question on Google AI Mode and returns the full answer text, its sources, each marked as used or only found and product cards as JSON. $0.0031 per answer, $3.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("Which running shoes are best for flat feet?", "google.ai_mode", max_price="0.01", idempotency_key="google-ai-mode-1")
answer = next(a for a in run if a["engine"] == "google.ai_mode")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 12 sources shown:

```json
{
  "engine": "google.ai_mode",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "The best running shoes for flat feet are stability trainers that use wide bases and gentle sidewalls to prevent excessive inward rolling (overpronation) without…",
  "citations": [
    {
      "url": "https://runrepeat.com/guides/best-flat-feet-running-shoes",
      "title": "7 Best Running Shoes For Flat Feet in 2026 | RunRepeat",
      "cited": true
    },
    {
      "url": "https://www.jdsports.com/sole-source/guides/running-shoes-for-flat-feet",
      "title": "Best Running Shoes for Flat Feet in 2026: Top Stability Pick",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "ASICS Men's Gel-Kayano 32",
      "price_text": "$65.00",
      "url": "https://www.google.com/search?ibp=oshop&prds=pvt:hg,pvo:29,mid:576462916262395637,imageDocid:14678021881497488437,gpcid:14740918848132291692,headlineOfferDocid:9712389529670596047,catalogid:14940176280313109889,productDocid:16215925634948582430,rds:PC_14740918848132291692%7CPROD_PC_14740918848132291692&q=product&sa=X&ved=2ahUKEwjy9KKN_KyYAxW9Nt4AHQqJE-sQgLcPeggIAggBCBQQAQ"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `places` | Stores, restaurants and hotels the answer lists, with address, phone, rating, opening status and coordinates | Ask for the best places nearby and see whether your business is listed, and where |

## Price and time

- $0.0031 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 64 answers here.
- How long it takes: half within 45 s, 90% within 92 s.

## Options

- **Region**: 206 verified locations.
- **Screenshot**: `screenshot=True`, charged only when captured.

## Good for

- See which sites are cited
- See recommended products
- See which businesses are recommended in each city

## Same company, other surfaces

- [Gemini website](gemini.web.md): website, $0.00225 per answer.
- [Google AI Overviews](google.ai_overview.md): website, $0.0016 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
