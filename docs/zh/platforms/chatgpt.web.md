# ChatGPT 网页回答采集接口（`chatgpt.web`）

用 AskCrawl 在ChatGPT 网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词、商品卡（JSON）。每条 $0.0018（约 ¥0.012），每千条 $1.80，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("Which running shoes are best for flat feet?", "chatgpt.web", max_price="0.01", idempotency_key="chatgpt-web-1")
answer = next(a for a in run if a["engine"] == "chatgpt.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "chatgpt.web",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "The best running shoes for flat feet are generally **stability running shoes with a wide, supportive base, comfortable cushioning, and enough room through the m…",
  "citations": [
    {
      "url": "https://www.runnersworld.com/gear/a25750345/running-shoes-flat-feet/",
      "title": "The 9 Best Running Shoes for Flat Feet in 2026",
      "site_name": "Shoes for Flat-Footed Runners",
      "cited": true
    },
    {
      "url": "https://runrepeat.com/guides/best-flat-feet-running-shoes",
      "title": "7 Best Running Shoes For Flat Feet in 2026",
      "site_name": "RunRepeat",
      "cited": true
    }
  ],
  "search_queries": [
    "best running shoes for flat feet stability shoes guide 2026"
  ],
  "products": [
    {
      "title": "ASICS GEL-KAYANO 33"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `entities` | 平台标出的品牌、商品等名称和类别 | 少做一步识别 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |
| `places` | 回答里列出的门店、餐厅、酒店：店名、地址、电话、评分、营业状态和坐标 | 问“附近哪家好”，看自己的店在不在里面、排第几 |

## 价格和时间

- 基础版每条 $0.0018（约 ¥0.012），完整版每条 $0.00225（约 ¥0.015），字段更多。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 111 条。
- 多久出结果：一半在 37 秒内，九成在 67 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 150 个。
- **截图**：`screenshot=True`（完整版），截到才收费。

## 适合做什么

- 看品牌有没有被提到
- 看 AI 搜了哪些词
- 看推荐了哪些商品和卖家

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
