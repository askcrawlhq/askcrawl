# Claude website answers API (`claude.web`)

AskCrawl asks your question on the Claude website and returns the full answer text and its sources as JSON. $0.0078 per answer, $7.80 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What are the best noise cancelling headphones under $200?", "claude.web", max_price="0.02", idempotency_key="claude-web-1")
answer = next(a for a in run if a["engine"] == "claude.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-12-22, text shortened, 2 of 5 sources shown:

```json
{
  "engine": "claude.web",
  "prompt": "What are the best noise cancelling headphones under $200?",
  "status": "answered",
  "text": "Based on current testing and reviews, here are some of the best noise cancelling headphones under $200:\n\n## Top Recommendations\n\n**Anker Soundcore Space Q45 Wir…",
  "citations": [
    {
      "url": "https://rtings.com/headphones/reviews/best/by-price/under-200"
    },
    {
      "url": "https://www.rtings.com/headphones/reviews/best/noise-cancelling-headphones-under-100"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.0078 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 25 answers here.
- How long it takes: half within 42 s, 90% within 43 s (17 runs on 2026-12-22).

## Options

- **Region**: 48 verified locations.

## Good for

- See whether a brand is mentioned
- See which sites are cited

## Same company, other surfaces

- [Claude API with web search](claude.api.md): official API, $0.0189 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
