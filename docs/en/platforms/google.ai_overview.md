# Google AI Overviews answers API (`google.ai_overview`)

AskCrawl asks your question on Google AI Overviews and returns the full answer text and its sources as JSON. $0.0016 per answer, $1.60 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "google.ai_overview", max_price="0.01", idempotency_key="google-ai-overview-1")
answer = next(a for a in run if a["engine"] == "google.ai_overview")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 6 sources shown:

```json
{
  "engine": "google.ai_overview",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "The \"best\" CRM for a small business depends on your budget, team size, and sales workflow, with top contenders including **Zoho CRM**, **Bigin by Zoho**, **HubS…",
  "citations": [
    {
      "url": "https://www.reddit.com/r/CRM/comments/1e5141p/best_and_inexpensive_crm_for_small_business"
    },
    {
      "url": "https://www.uschamber.com/co/start/strategy/low-cost-crm-tools"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.0016 per answer on the basic tier, $0.0047 on the full tier with more fields. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 125 answers here.
- How long it takes: half within 37 s, 90% within 57 s.

## Options

- **Region**: 48 verified locations.

## Good for

- See who AI Overviews cite
- Full tier: see organic rankings in the same result
- See who is recommended in each state or city

## Same company, other surfaces

- [Gemini website](gemini.web.md): website, $0.00225 per answer.
- [Google AI Mode](google.ai_mode.md): website, $0.0031 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
