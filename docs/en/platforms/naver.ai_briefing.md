# Naver AI Briefing answers API (`naver.ai_briefing`)

AskCrawl asks your question on Naver AI Briefing and returns the full answer text and its sources as JSON. $0.0021 per answer, $2.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "naver.ai_briefing", max_price="0.01", idempotency_key="naver-ai-briefing-1")
answer = next(a for a in run if a["engine"] == "naver.ai_briefing")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 10 sources shown:

```json
{
  "engine": "naver.ai_briefing",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "소규모 비즈니스에 가장 적합한 CRM 소프트웨어는 비즈니스의 특정 요구 사항, 예산, 성장 계획에 따라 달라지므로, 여러 옵션을 비교하여 선택하는 것이 중요합니다.\n\n### 주요 CRM 소프트웨어 비교\n\n| 소프트웨어 | 주요 강점 | 특징 |\n|---|---|---|\n| HubSpot…",
  "citations": [
    {
      "url": "https://www.zoho.com/crm/small-business-crm-software?srcPlan=NewCRM&cxsrc_param=capabilities"
    },
    {
      "url": "https://www.larksuite.com/en_us/blog/best-crm-software"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Pages behind the answer, marked as used in the answer or only found where possible | Find the sites and pages AI relies on |

## Price and time

- $0.0021 per answer on the basic tier, $0.0047 on the full tier with more fields. A quote is free, and `max_price` caps the whole run.
- New accounts get $0.20, enough for about 95 answers here.
- How long it takes: half within 37 s, 90% within 41 s.

## Options

- **Region**: 1 verified locations.

## Good for

- The Korean market

## Same company, other surfaces

- [Naver AI Tab](naver.ai_tab.md): website, $0.0021 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
