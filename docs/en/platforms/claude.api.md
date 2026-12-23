# Claude API with web search: answers and sources as JSON (`claude.api`)

AskCrawl asks your question on Claude API with web search and returns the full answer text, its sources, each marked as used or only found and the searches the AI ran as JSON. $0.0189 per answer, $18.90 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "claude.api", max_price="0.04", idempotency_key="claude-api-1")
answer = next(a for a in run if a["engine"] == "claude.api")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "claude.api",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "I'll look up current recommendations to give you an up-to-date answer.There's no single best CRM for everyone, but several options come up consistently in 2026 …",
  "citations": [
    {
      "url": "https://www.techradar.com/uk/news/software/-devices-based-around-software-we-can-t-control-it-s-terrifying-1206500",
      "title": "Best small business CRM of 2026",
      "cited": true
    },
    {
      "url": "https://ones.com/blog/top-10-crm-software-picks-for-small-business-2026/",
      "title": "Top 10 CRM Software Picks for Small Business [2026]",
      "cited": true
    }
  ],
  "search_queries": [
    "best CRM software for small businesses 2026"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |

## Price and time

- $0.0189 per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 10 answers here.
- How long it takes: half within 7 s, 90% within 8 s.

## Good for

- See what the AI searched for
- See which sites are cited

## Same company, other surfaces

- [Claude website](claude.web.md): website, $0.0078 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
