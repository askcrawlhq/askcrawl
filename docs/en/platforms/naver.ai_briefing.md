# Naver AI Briefing answers API (`naver.ai_briefing`)

AskCrawl asks your question on Naver AI Briefing and returns the full answer text as JSON. Source list only, usage unknown · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.0021` per answer, `$2.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "naver.ai_briefing")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "naver.ai_briefing",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "소규모 비즈니스에 가장 적합한 CRM 소프트웨어는 비즈니스의 특정 요구 사항, 예산, 성장 계획에 따라 달라지므로, 여러 옵션을 비교하여 선택하는 것이 중요합니다.\n\n### 주요 CRM 소프트웨어 비교\n\n| 소프트웨어 | 주요 강점 | 특징 |\n|---|---|---|\n| HubSpot…",
  "citations": [
    {
      "position": 1,
      "cited": null
    },
    {
      "position": 2,
      "cited": null
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.0021` per answer on the basic tier, `$0.0047` on the full tier ([field differences](../reference/README.md)). A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 95 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 37 s, 90% within 41 s.

## Options

- **Location**: basic fixed country KR / full fixed country KR. Check `conditions.actual`. Leave unknown values blank.

## Good for

- The Korean market

## Same company, other surfaces

- [Naver AI Tab](naver.ai_tab.md): website, `$0.0021` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/naver-ai-briefing/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-naver.ai_briefing) · 2026-12-28 · [中文](../../zh/platforms/naver.ai_briefing.md)
