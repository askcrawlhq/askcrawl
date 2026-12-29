# ChatGPT website answers API (`chatgpt.web`)

AskCrawl asks your question on the ChatGPT website and returns the full answer text and product cards as JSON. Citation flags · search queries available · screenshots on full only. Basic: `$0.0018` per answer, `$1.80` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "chatgpt.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 12 sources shown:

```json
{
  "engine": "chatgpt.web",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "The best running shoes for flat feet are generally **stability running shoes with a wide, supportive base, comfortable cushioning, and enough room through the m…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.runnersworld.com/gear/a25750345/running-shoes-flat-feet/",
      "title": "The 9 Best Running Shoes for Flat Feet in 2026",
      "site_name": "Shoes for Flat-Footed Runners",
      "cited": true
    },
    {
      "position": 2,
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
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `entities` | Brands and products labelled by the platform, with their type | Skip one step of brand detection |
| `images` | Images in the answer and the pages they come from | See which images are used |
| `places` | Stores, restaurants and hotels the answer lists, with address, phone, rating, opening status and coordinates | Ask for nearby options, then check your store’s address and position in the list |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0018` per answer on the basic tier, `$0.00225` on the full tier ([field differences](../reference/README.md)). A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 111 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 37 s, 90% within 67 s.

## Options

- Full captures the mobile website. Keep it separate from basic.
- **Location**: basic choose country `country` / full choose country `country` US states. Check `conditions.actual`. Leave unknown values blank.
- **Screenshot**: Full tier only (`tier="full"`). Use `screenshot=True` to request a screenshot. Add `$0.0005` only if captured. With no other add-ons, the maximum is `$0.00275` per result.

## Good for

- Compare the buyer’s wording with `search_queries`
- Check which brands, products and sellers appear in the answer

[Worked example and output](../answers/real-chatgpt-answers-with-citations.md)

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/chatgpt-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-chatgpt.web) · 2026-12-28 · [中文](../../zh/platforms/chatgpt.web.md)
