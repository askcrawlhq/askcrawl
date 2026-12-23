# Naver AI Tab answers API (`naver.ai_tab`)

AskCrawl asks your question on Naver AI Tab and returns the full answer text and its sources, each marked as used or only found as JSON. $0.0021 per answer, $2.10 per 1,000, no monthly fee. Answers that are not collected are free.

## Run it

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # No sign-up: returns the saved answer below. Your own key collects live answers
run = client.ask_many("What is the best CRM software for small businesses?", "naver.ai_tab", max_price="0.01", idempotency_key="naver-ai-tab-1")
answer = next(a for a in run if a["engine"] == "naver.ai_tab")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## What comes back

A real answer captured on 2026-11-29, text shortened, 2 of 6 sources shown:

```json
{
  "engine": "naver.ai_tab",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "소규모 기업에는 **무료 기능과 협업 통합을 중시하면 Lark**, 마케팅과 영업을 함께 관리하려면 **HubSpot**, 확장성과 인공지능 기능을 원하면 **Salesforce**가 적합해요. 비용은 10인 이하 기준 계정당 월 약 1.5만 ~ 8만 원을 예상할 수 있으므로, 무료 또…",
  "citations": [
    {
      "url": "https://blog.naver.com/blogbox_/224469745212",
      "cited": true
    },
    {
      "url": "https://www.larksuite.com/ko_kr/blog/best-free-crm-software",
      "cited": true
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
- Full tier: see Naver Shopping products, discounts and delivery

## Same company, other surfaces

- [Naver AI Briefing](naver.ai_briefing.md): website, $0.0021 per answer.

The website, the app and the official API give different answers. Collect and count them separately.

[All platforms](README.md) · [Find it by question](../answers/README.md) · [Docs](https://www.askcrawl.com/docs/) · [Get a key](https://www.askcrawl.com/console/keys/?utm_source=github-docs)
