# Google AI Mode 回答采集接口（`google.ai_mode`）

用 AskCrawl 在Google AI Mode 里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、商品卡（JSON）。每条 $0.0031（约 ¥0.021），每千条 $3.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("Which running shoes are best for flat feet?", "google.ai_mode", max_price="0.01", idempotency_key="google-ai-mode-1")
answer = next(a for a in run if a["engine"] == "google.ai_mode")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "google.ai_mode",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "The best running shoes for flat feet are stability trainers that use wide bases and gentle sidewalls to prevent excessive inward rolling (overpronation) without…",
  "citations": [
    {
      "url": "https://runrepeat.com/guides/best-flat-feet-running-shoes",
      "title": "7 Best Running Shoes For Flat Feet in 2026 | RunRepeat",
      "cited": true
    },
    {
      "url": "https://www.jdsports.com/sole-source/guides/running-shoes-for-flat-feet",
      "title": "Best Running Shoes for Flat Feet in 2026: Top Stability Pick",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "ASICS Men's Gel-Kayano 32",
      "price_text": "$65.00",
      "url": "https://www.google.com/search?ibp=oshop&prds=pvt:hg,pvo:29,mid:576462916262395637,imageDocid:14678021881497488437,gpcid:14740918848132291692,headlineOfferDocid:9712389529670596047,catalogid:14940176280313109889,productDocid:16215925634948582430,rds:PC_14740918848132291692%7CPROD_PC_14740918848132291692&q=product&sa=X&ved=2ahUKEwjy9KKN_KyYAxW9Nt4AHQqJE-sQgLcPeggIAggBCBQQAQ"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `places` | 回答里列出的门店、餐厅、酒店：店名、地址、电话、评分、营业状态和坐标 | 问“附近哪家好”，看自己的店在不在里面、排第几 |

## 价格和时间

- 基础版每条 $0.0031（约 ¥0.021）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 64 条。
- 多久出结果：一半在 45 秒内，九成在 92 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 206 个。
- **截图**：`screenshot=True`，截到才收费。

## 适合做什么

- 看引用了哪些网站
- 看推荐了哪些商品
- 看各城市推荐了哪些门店

## 同一家的其他入口

- [Gemini 网页](gemini.web.md)：网页，每条 $0.00225。
- [Google AI 概览](google.ai_overview.md)：网页，每条 $0.0016。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
