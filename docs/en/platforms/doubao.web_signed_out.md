# Doubao Web (signed out) answers API (`doubao.web_signed_out`)

AskCrawl asks your question on Doubao Web (signed out) and returns the full answer text as JSON. Source list only, usage unknown · search queries available · for screenshots, [select an engine with image capture](../reference/README.md#screenshots-and-platform-links). Basic: `$0.00625` per answer, `$6.25` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "doubao.web_signed_out")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer, text shortened, 2 of 22 sources shown:

```json
{
  "engine": "doubao.web_signed_out",
  "prompt": "中小企业用什么CRM系统好？",
  "status": "answered",
  "text": "一句话结论：没有最好，优先按场景匹配；绝大多数中小企业优先选国内 SaaS，轻量小团队可以先用免费/低价版跑流程，B2B、私域、工贸、外贸再定向挑。\n\n国内主流\n1. 销帮帮 / EC（企微 SCRM 方向）\n   适合靠企业微信获客、私域转化、外勤销售；跟进提醒、客户防撞单、聊天关联客户记录做得贴近国内销售习惯，上手…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.iesdouyin.com/share/video/7699331560521385573",
      "title": "2026国内外CRM热门盘点：8款主流CRM系统怎么选？ 本期整理简道云CRM管理系统、销售易、纷享销客、神州云动CloudCC、Salesforce、Microsoft Dynamics 365",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.iesdouyin.com/share/video/7626678453391166747",
      "title": "2026年适合小微企业的客户管理软件排名 #客户管理软件 #客户管理系统 #crm软件 #crm系统 #客户管理",
      "cited": null
    }
  ],
  "search_queries": [
    "中小企业CRM推荐 2026",
    "适合小微企业CRM对比 价格 功能 优缺点",
    "中小企业CRM系统怎么选"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.00625` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 32 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 28 s, 90% within 60 s.

## Good for

- Check whether the signed-out answer names your brand
- Compare the search terms with the product names in the question

## Same company, other surfaces

- [Doubao Web](doubao.web.md): website, `$0.0191` per answer.
- [Douyin AI Search](douyin.ai_search.md): website, `$0.0253` per answer.
- [Doubao App](doubao.app.md): mobile app, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/doubao-web-signed-out/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-doubao.web_signed_out) · 2026-12-28 · [中文](../../zh/platforms/doubao.web_signed_out.md)
