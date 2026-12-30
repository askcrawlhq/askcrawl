# ERNIE (Wenxin) App answers API (`ernie.app`)

AskCrawl asks your question on ERNIE (Wenxin) App and returns the full answer text and product cards as JSON. Source list only, usage unknown · for search queries, [choose another engine](../reference/README.md#sources-and-search-queries) · optional screenshot. Basic: `$0.0221` per answer, `$22.10` per 1,000, no monthly fee. Answers that are not collected are free.

## Read a free saved answer

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # Saved sample, no sign-up or charge
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "ernie.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## Basic sample excerpt

AI-generated answers, kept as captured. AskCrawl has not fact-checked them. URLs omitted. A real answer captured on 2026-11-29, text shortened, 2 of 14 sources shown:

```json
{
  "engine": "ernie.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "**敏感肌首选纯物理或无酒精配方，安耐晒粉金瓶、薇诺娜、芳珂口碑最稳**。\n\n### 🧴 按需求选：4款高口碑敏感肌防晒\n\n- **安耐晒 亲肤型防晒乳 粉金瓶**：**无酒精高倍防晒**，上脸温和不刺激，**普通洗面奶即可洗净**。\n- **薇诺娜 时光修护防晒乳**：**高倍防晒兼修护**，涂完不泛白，素颜出门自然…",
  "citations": [
    {
      "position": 1,
      "title": "后悔没早用！哪个牌子防晒霜最好用又便宜？口碑十大好用又平价防晒霜护肤党种草指南",
      "site_name": "百家号",
      "cited": null
    },
    {
      "position": 2,
      "title": "薇诺娜防晒霜值得买吗？2026年热门推荐的三款高性价比防晒霜，效果如何，敏感肌也能放心使用！",
      "site_name": "百家号",
      "cited": null
    }
  ],
  "products": [
    {
      "title": "薇诺娜【外防内养】时光修护防晒乳50g SPF50+PA++++抵御光老紧致抗皱 时光修护防晒乳50g *1支",
      "price_text": "100",
      "seller": "薇美护肤品小店",
      "platform": "jd"
    }
  ]
}
```

| Field | What it is | Use it to |
|---|---|---|
| `citations` | Sources listed on basic | Check URLs against the text |
| `follow_ups` | Questions the AI suggests next | Grow your question list |
| `products` | Products with price, label, rating, seller offers and more, where available | See whether your products are recommended |
| `images` | Images in the answer and the pages they come from | See which images are used |

This engine lists sources. Keep usage unknown when counting citations.

## Price and time

- `$0.0221` per answer on the basic tier. A quote is free, and `max_price` caps the whole run.
- New accounts get `$0.20` in trial credit. Up to 100 answers can be outstanding at once. The limit per answer, including add-ons, is `$0.03`. Across jobs this covers 9 basic answers without add-ons.
- Failed collections are free. Returned refusals and no-answer results are billed at the selected tier.
- How long it takes: half within 72 s; supports completion webhooks.

## Options

- **Screenshot**: Basic tier. Use `screenshot=True` to request a screenshot and the platform’s share link. Add `$0.0191` only if captured. With no other add-ons, the maximum is `$0.0412` per result. This exceeds the trial limit per answer. Top up first.

## Good for

- See JD products
- Collect suggested follow-up questions

## Same company, other surfaces

- [ERNIE (Wenxin) Web](ernie.web.md): website, `$0.0021` per answer.
- [ERNIE (Wenxin) Web (with screenshots)](ernie.web_screenshot.md): website, `$0.0191` per answer.
- [Baidu AI Search](baidu.ai_search.md): website, `$0.00625` per answer.

Keep results from different surfaces separate.

[All platforms](README.md) · [Find by field](../reference/README.md) · [Questions](../answers/README.md) · [Options and pricing](https://www.askcrawl.com/engines/ernie-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-ernie.app) · 2026-12-28 · [中文](../../zh/platforms/ernie.app.md)
