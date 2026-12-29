# Meta AI website answers API (`meta_ai.web`)

AskCrawl asks your question on the Meta AI website and returns the full answer text and product cards as JSON. Citation flags · search queries available · screenshots on full only. Basic: `$0.00375` per answer, `$3.75` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "meta_ai.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 18 sources shown:

```json
{
  "engine": "meta_ai.web",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "For flat feet, look for stability shoes, not just soft neutral shoes. They guide your foot so it doesn't roll inward too much, which is what usually causes arch…",
  "citations": [
    {
      "position": 1,
      "title": "Best Running Shoes for Flat Feet 2026",
      "site_name": "fit2run.com",
      "cited": true
    },
    {
      "position": 2,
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
      "price_text": "$109.95"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `images` | Images in the answer and the pages they come from | See which images are used |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.00375` per answer on the basic tier, `$0.00375` on the full tier ([field differences](../reference/README.md)). A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 53 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 28 s, 90% within 39 s.

## Options

- **Location**: basic fixed country US / full choose country `country` US states. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Full tier only (`tier="full"`). Use `screenshot=True` to request a screenshot. Add `$0.0005` only if captured. With no other add-ons, the maximum is `$0.00425` per result.

## Good for

- Check the search terms against the brands and Instagram accounts in the answer
- Use the full tier to review local business recommendations

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/meta-ai-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-meta_ai.web) · 2026-12-28 · [中文](../../zh/platforms/meta_ai.web.md)
