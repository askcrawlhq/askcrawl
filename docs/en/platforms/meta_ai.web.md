# Meta AI website answers API (`meta_ai.web`)

AskCrawl asks your question on the Meta AI website and returns the full answer text, its sources, each marked as used or only found, the searches the AI ran and product cards as JSON. $0.00375 per answer, $3.75 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("Which running shoes are best for flat feet?", "meta_ai.web", max_price="0.01", idempotency_key="meta-ai-web-1")
answer = next(a for a in run if a["engine"] == "meta_ai.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 18 sources shown:

```json
{
  "engine": "meta_ai.web",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "For flat feet, look for stability shoes, not just soft neutral shoes. They guide your foot so it doesn't roll inward too much, which is what usually causes arch…",
  "citations": [
    {
      "url": "https://www.fit2run.com/blogs/news/best-running-shoes-for-flat-feet-2026",
      "title": "Best Running Shoes for Flat Feet 2026",
      "site_name": "fit2run.com",
      "cited": true
    },
    {
      "url": "https://www.hoka.com/en/us/mens-everyday-running-shoes/gaviota-6/198605522604.html?fbclid=IwAR6vHp1ML1UAYBTbgwDbyEm5c1DHTFVdzBFWUeQ7IAI5IRYPy01x_14mjuvI2A_maisc_wbyWc03SQfuYMo3MGW0P1Q",
      "title": "Men's Gaviota 6",
      "site_name": "HOKA",
      "cited": true
    }
  ],
  "search_queries": [
    "best running shoes flat feet 2026 stability arch support"
  ],
  "products": [
    {
      "title": "Brooks Adrenaline GTS 25 Running Shoe - Men's",
      "price_text": "$109.95",
      "url": "https://www.als.com/brooks-adrenaline-gts-25-running-shoe-mens-10613003/p?channable=06820169640031303631333030335f333130303632350a&idsku=3100625&fbclid=IwAR4K8EAaFm5Oyocf0mop22co7G1ISkG30DushTILm1T_jMX4hlNsz6Q81AAKIg_maisc_FHyL2jgwRX2mdFPvxJgIPA"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `images` | Images in the answer and the pages they come from | See which images are used |

## Price and time

- $0.00375 per answer on the basic tier, $0.00375 on the full tier with more fields. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 53 answers here.
- How long it takes: half within 28 s, 90% within 39 s.

## Options

- **Region**: 230 verified locations.
- **Screenshot**: `screenshot=True` (full tier), charged only when captured.

## Good for

- See which brands and Instagram accounts are mentioned
- See what the AI searched for
- Full tier: see which businesses are recommended

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
