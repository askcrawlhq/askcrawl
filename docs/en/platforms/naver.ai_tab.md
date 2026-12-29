# Naver AI Tab answers API (`naver.ai_tab`)

AskCrawl asks your question on Naver AI Tab and returns the full answer text as JSON. Citation flags · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0021` per answer, `$2.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "naver.ai_tab")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 6 sources shown:

```json
{
  "engine": "naver.ai_tab",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "소규모 기업에는 **무료 기능과 협업 통합을 중시하면 Lark**, 마케팅과 영업을 함께 관리하려면 **HubSpot**, 확장성과 인공지능 기능을 원하면 **Salesforce**가 적합해요. 비용은 10인 이하 기준 계정당 월 약 1.5만 ~ 8만 원을 예상할 수 있으므로, 무료 또…",
  "citations": [
    {
      "position": 1,
      "url": "https://blog.naver.com/blogbox_/224469745212",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://www.larksuite.com/ko_kr/blog/best-free-crm-software",
      "cited": true
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0021` per answer on the basic tier, `$0.0047` on the full tier ([field differences](../reference/README.md)). A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 95 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 37 s, 90% within 41 s.

## Options

- **Location**: basic fixed country KR / full fixed country KR. Check `conditions.actual`. Leave unknown values blank.

## Good for

- The Korean market
- Full tier: see Naver Shopping products, discounts and delivery

## Same company, other surfaces

- [Naver AI Briefing](naver.ai_briefing.md): website, `$0.0021` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/naver-ai-tab/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-naver.ai_tab) · 2026-12-28 · [中文](../../zh/platforms/naver.ai_tab.md)
