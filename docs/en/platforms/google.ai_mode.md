# Google AI Mode answers API (`google.ai_mode`)

AskCrawl asks your question on Google AI Mode and returns the full answer text and product cards as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.0031` per answer, `$3.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "google.ai_mode")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 12 sources shown:

```json
{
  "engine": "google.ai_mode",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "The best running shoes for flat feet are stability trainers that use wide bases and gentle sidewalls to prevent excessive inward rolling (overpronation) without…",
  "citations": [
    {
      "position": 1,
      "title": "7 Best Running Shoes For Flat Feet in 2026 | RunRepeat",
      "cited": true
    },
    {
      "position": 2,
      "title": "Best Running Shoes for Flat Feet in 2026: Top Stability Pick",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "ASICS Men's Gel-Kayano 32",
      "price_text": "$65.00"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `places` | Stores, restaurants and hotels the answer lists, with address, phone, rating, opening status and coordinates | Ask for nearby options, then check your store’s address and position in the list |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0031` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 64 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 45 s, 90% within 92 s.

## Options

- **Location**: basic choose country `country` US states cities. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot. Add `$0.0005` only if captured. With no other add-ons, the maximum is `$0.0036` per result.

## Good for

- Separate URLs marked `cited: true` from product cards and compare the listed businesses by city

## Same company, other surfaces

- [Gemini website](gemini.web.md): website, `$0.00225` per answer.
- [Google AI Overviews](google.ai_overview.md): website, `$0.0016` per answer.

Keep results from different surfaces separate.

[Worked example and output](../answers/export-perplexity-ai-mode-sources.md)

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/google-ai-mode/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-google.ai_mode) · 2026-12-28 · [中文](../../zh/platforms/google.ai_mode.md)
