# Perplexity website answers API (`perplexity.web`)

AskCrawl asks your question on the Perplexity website and returns the full answer text as JSON. Citation flags · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0032` per answer, `$3.20` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "perplexity.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "perplexity.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "For most small businesses, HubSpot CRM is a strong all-around choice because it’s easy to adopt, has a useful free plan, and covers contact and sales-pipeline m…",
  "citations": [
    {
      "position": 1,
      "url": "https://toolrankers.com/best/crm-software/",
      "title": "Best CRM for Small Businesses (2026) | ToolRankers",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://fitsmallbusiness.com/best-crm-for-small-business/",
      "title": "9 Best CRM for Small Bus…",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `follow_ups` | Questions the AI suggests next | Grow your question list |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0032` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 62 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 48 s, 90% within about 2 min.

## Options

- **Location**: basic choose country `country`. Check `conditions.actual`. Leave unknown values blank.

## Good for

- Count answers with an explicit citation for each domain
- Turn suggested follow-ups into prompts for the next run

## Same company, other surfaces

- [Perplexity Sonar API](perplexity.api.md): official API, `$0.0092` per answer.

Keep results from different surfaces separate.

[Worked example and output](../answers/export-perplexity-ai-mode-sources.md)

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/perplexity-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-perplexity.web) · 2026-12-28 · [中文](../../zh/platforms/perplexity.web.md)
