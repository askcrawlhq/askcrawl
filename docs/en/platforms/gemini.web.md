# Gemini website answers API (`gemini.web`)

AskCrawl asks your question on the Gemini website and returns the full answer text as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.00225` per answer, `$2.25` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "gemini.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "gemini.web",
  "prompt": "What are the best noise cancelling headphones under $200?",
  "status": "answered",
  "text": "The Sony ULT Wear and Sennheiser Accentum Plus are the strongest overall noise-cancelling headphones under $200, depending on whether you prioritize heavy bass …",
  "citations": [
    {
      "position": 1,
      "url": "https://www.techradar.com/audio/headphones/the-best-noise-cancelling-headphones",
      "title": "The best noise cancelling headphones for all budgets ... - TechRadar",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://recordingnow.com/blog/best-noise-cancelling-headphones-under-100/",
      "title": "Best Noise Cancelling Over-Ear Headphones under $100 (2026)",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |
| `places` | Stores, restaurants and hotels the answer lists, with address, phone, rating, opening status and coordinates | Ask for nearby options, then check your store’s address and position in the list |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.00225` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 88 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 39 s, 90% within 78 s.

## Options

- **Location**: basic choose country `country` US states. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot. Add `$0.0005` only if captured. With no other add-ons, the maximum is `$0.00275` per result.

## Good for

- Locate the brand mention and export URLs marked `cited: true` for that answer

## Same company, other surfaces

- [Google AI Overviews](google.ai_overview.md): website, `$0.0016` per answer.
- [Google AI Mode](google.ai_mode.md): website, `$0.0031` per answer.

Keep results from different surfaces separate.

[Worked example and output](../answers/gemini-web-answers-api.md)

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/gemini-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-gemini.web) · 2026-12-28 · [中文](../../zh/platforms/gemini.web.md)
