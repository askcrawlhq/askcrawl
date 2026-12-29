# Doubao Web answers API (`doubao.web`)

AskCrawl asks your question on Doubao Web and returns the full answer text and product cards as JSON. Citation flags · search queries available · optional screenshot. Basic: `$0.0191` per answer, `$19.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "doubao.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. A real answer captured on 2026-11-29, text shortened, 2 of 12 sources shown:

```json
{
  "engine": "doubao.web",
  "prompt": "中小企业用什么CRM软件比较好？",
  "status": "answered",
  "text": "# 中小企业CRM推荐（国内SaaS为主，优先轻量、低成本、开箱即用）\n> 一句话选型原则：**小微企业优先SaaS云版本，不用自建服务器；销售团队小先试用免费版；工贸/有进销存需求，优先选能和订单库存打通的；在用金蝶/用友ERP，直接选同厂商CRM，数据打通最省事**\n\n## ✅ 国内主流CRM（最适合国内中小企业）…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.iesdouyin.com/share/video/7676408226384071988",
      "title": "还在纠结 CRM 客户管理系统怎么选？。一张表帮你对比市面上主流 6 款 CRM，不同行业直接抄作业！\n👉橙子 CRM，主打中小企业销售，批发零售、教培、线下门店、房产都能用。性价比高，上手简单，多平",
      "site_name": "抖音",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://www.iesdouyin.com/share/video/7701912483367243017",
      "title": "10款CRM横向对比，中小企业怎么选。选CRM，先看业务是否匹配，再看功能多少。\n\n这篇用两张对比表，整理10款CRM的市场定位、核心能力、突出优势、适用场景与选型提示，供中小企业对照参考。\n\n如果你",
      "site_name": "抖音",
      "cited": false
    }
  ],
  "search_queries": [
    "中小企业CRM软件推荐 2026",
    "中小企业CRM对比 便宜好用",
    "中小企业CRM软件怎么选"
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources and citation flags | Check URLs against the text |
| `search_queries` | What the AI searched for before answering | Use them directly as topics and keywords |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `videos` | Videos in the answer, with author and length | Find videos and creators to work with |

Only `cited: true` counts as an explicit citation. `false` means listed only. Null or missing means unknown.

## Price and time

- `$0.0191` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 10 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within about 2 min, 90% within about 8 min.

## Options

- **Location**: basic province via `region="广东"`. Check `conditions.actual`. Leave unknown values blank.
- **Thinking mode**: `thinking=True`, `$0.0191` extra when it was used. Top up first. The maximum exceeds the trial limit per answer.
- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0382` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See whether a brand is mentioned
- See cited sources

## Same company, other surfaces

- [Doubao Web (signed out)](doubao.web_signed_out.md): website, `$0.00625` per answer.
- [Douyin AI Search](douyin.ai_search.md): website, `$0.0253` per answer.
- [Doubao App](doubao.app.md): mobile app, `$0.0191` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/doubao-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-doubao.web) · 2026-12-28 · [中文](../../zh/platforms/doubao.web.md)
