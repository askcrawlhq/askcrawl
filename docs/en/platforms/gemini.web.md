# Gemini website answers API (`gemini.web`)

AskCrawl asks your question on the Gemini website and returns the full answer text and its sources, each marked as used or only found as JSON. $0.00225 per answer, $2.25 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What are the best noise cancelling headphones under $200?", "gemini.web", max_price="0.01", idempotency_key="gemini-web-1")
answer = next(a for a in run if a["engine"] == "gemini.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "gemini.web",
  "prompt": "What are the best noise cancelling headphones under $200?",
  "status": "answered",
  "text": "The Sony ULT Wear and Sennheiser Accentum Plus are the strongest overall noise-cancelling headphones under $200, depending on whether you prioritize heavy bass …",
  "citations": [
    {
      "url": "https://www.techradar.com/audio/headphones/the-best-noise-cancelling-headphones",
      "title": "The best noise cancelling headphones for all budgets ... - TechRadar",
      "cited": true
    },
    {
      "url": "https://recordingnow.com/blog/best-noise-cancelling-headphones-under-100/",
      "title": "Best Noise Cancelling Over-Ear Headphones under $100 (2026)",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |
| `places` | Stores, restaurants and hotels the answer lists, with address, phone, rating, opening status and coordinates | Ask for the best places nearby and see whether your business is listed, and where |

## Price and time

- $0.00225 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 88 answers here.
- How long it takes: half within 39 s, 90% within 78 s.

## Options

- **Region**: 207 verified locations.
- **Screenshot**: `screenshot=True`, charged only when captured.

## Good for

- See whether a brand is mentioned
- See which sites are cited

## Same company, other surfaces

- [Google AI Overviews](google.ai_overview.md): website, $0.0016 per answer.
- [Google AI Mode](google.ai_mode.md): website, $0.0031 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
