# Microsoft Copilot website answers API (`copilot.web`)

AskCrawl asks your question on the Microsoft Copilot website and returns the full answer text and its sources, each marked as used or only found as JSON. $0.00415 per answer, $4.15 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "copilot.web", max_price="0.01", idempotency_key="copilot-web-1")
answer = next(a for a in run if a["engine"] == "copilot.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 5 sources shown:

```json
{
  "engine": "copilot.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "There isn't one single \"best\" CRM for every small business. The right choice depends on your budget, team size, sales process, and growth plans.\n\nHere are the o…",
  "citations": [
    {
      "url": "https://www.eamped.com/best-crm-software-small-business-2026/",
      "title": "Best CRM Software for Small Business 2026: 6 Top Picks Compared - eAmped",
      "cited": true
    },
    {
      "url": "https://www.capterra.com/small-business-crm-software/",
      "title": "Best Small Business CRM Software 2026 | Capterra",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.00415 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 48 answers here.
- How long it takes: half within 30 s, 90% within 84 s.

## Options

- **Region**: 241 verified locations.

## Good for

- See whether a brand is mentioned

## Same company, other surfaces

- [Bing Copilot Search](bing.copilot_search.md): website, $0.0013 per answer.
- [Bing China AI Answers](bing_cn.ai_search.md): website, $0.0191 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
