# Amazon 购物助手回答采集接口（`amazon.assistant`）

用 AskCrawl 在Amazon 购物助手里提问：给它问题，返回回答原文、商品卡（JSON）。每条 $0.0113（约 ¥0.076），每千条 $11.30，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("Which running shoes are best for flat feet?", "amazon.assistant", max_price="0.03", idempotency_key="amazon-assistant-1")
answer = next(a for a in run if a["engine"] == "amazon.assistant")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

真实回答，正文截短：

```json
{
  "engine": "amazon.assistant",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "For flat feet, reviewers and a podiatrist-written guide most often point to stability shoes. These have guide rails or a guidance system that limits inward roll…",
  "products": [
    {
      "title": "Brooks Women's Adrenaline GTS 25 Running Shoe",
      "platform": "amazon",
      "url": "https://www.amazon.com/dp/B0DM36SKZG"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |

## 价格和时间

- 基础版每条 $0.0113（约 ¥0.076）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 17 条。
- 多久出结果：一半在约 5 分钟内，九成在约 32 分钟内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 10 个。

## 适合做什么

- 看推荐了哪些 ASIN 和推荐理由
- 看追问

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
