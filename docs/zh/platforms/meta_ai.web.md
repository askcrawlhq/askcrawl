# Meta AI 网页回答采集接口（`meta_ai.web`）

用 AskCrawl 在Meta AI 网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词、商品卡（JSON）。每条 $0.00375（约 ¥0.025），每千条 $3.75，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("Which running shoes are best for flat feet?", "meta_ai.web", max_price="0.01", idempotency_key="meta-ai-web-1")
answer = next(a for a in run if a["engine"] == "meta_ai.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，18 条来源只列 2 条：

```json
{
  "engine": "meta_ai.web",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "For flat feet, look for stability shoes, not just soft neutral shoes. They guide your foot so it doesn't roll inward too much, which is what usually causes arch…",
  "citations": [
    {
      "url": "https://www.fit2run.com/blogs/news/best-running-shoes-for-flat-feet-2026",
      "title": "Best Running Shoes for Flat Feet 2026",
      "site_name": "fit2run.com",
      "cited": true
    },
    {
      "url": "https://www.hoka.com/en/us/mens-everyday-running-shoes/gaviota-6/198605522604.html?fbclid=IwAR6vHp1ML1UAYBTbgwDbyEm5c1DHTFVdzBFWUeQ7IAI5IRYPy01x_14mjuvI2A_maisc_wbyWc03SQfuYMo3MGW0P1Q",
      "title": "Men's Gaviota 6",
      "site_name": "HOKA",
      "cited": true
    }
  ],
  "search_queries": [
    "best running shoes flat feet 2026 stability arch support"
  ],
  "products": [
    {
      "title": "Brooks Adrenaline GTS 25 Running Shoe - Men's",
      "price_text": "$109.95",
      "url": "https://www.als.com/brooks-adrenaline-gts-25-running-shoe-mens-10613003/p?channable=06820169640031303631333030335f333130303632350a&idsku=3100625&fbclid=IwAR4K8EAaFm5Oyocf0mop22co7G1ISkG30DushTILm1T_jMX4hlNsz6Q81AAKIg_maisc_FHyL2jgwRX2mdFPvxJgIPA"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |

## 价格和时间

- 基础版每条 $0.00375（约 ¥0.025），完整版每条 $0.00375（约 ¥0.025），字段更多。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 53 条。
- 多久出结果：一半在 28 秒内，九成在 39 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 230 个。
- **截图**：`screenshot=True`（完整版），截到才收费。

## 适合做什么

- 看提到了哪些品牌和 Instagram 账号
- 看 AI 搜了哪些词
- 完整版看推荐了哪些门店

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
