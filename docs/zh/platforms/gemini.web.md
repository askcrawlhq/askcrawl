# Gemini 网页回答采集接口（`gemini.web`）

用 AskCrawl 在Gemini 网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.00225（约 ¥0.015），每千条 $2.25，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What are the best noise cancelling headphones under $200?", "gemini.web", max_price="0.01", idempotency_key="gemini-web-1")
answer = next(a for a in run if a["engine"] == "gemini.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "gemini.web",
  "prompt": "What are the best noise cancelling headphones under $200?",
  "status": "answered",
  "text": "The Sony ULT Wear and Sennheiser Accentum Plus are the strongest overall noise-cancelling headphones under $200, depending on whether you prioritize heavy bass …",
  "citations": [
    {
      "url": "https://www.techradar.com/audio/headphones/the-best-noise-cancelling-headphones",
      "title": "The best noise cancelling headphones for all budgets ... - TechRadar",
      "cited": true
    },
    {
      "url": "https://recordingnow.com/blog/best-noise-cancelling-headphones-under-100/",
      "title": "Best Noise Cancelling Over-Ear Headphones under $100 (2026)",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |
| `places` | 回答里列出的门店、餐厅、酒店：店名、地址、电话、评分、营业状态和坐标 | 问“附近哪家好”，看自己的店在不在里面、排第几 |

## 价格和时间

- 基础版每条 $0.00225（约 ¥0.015）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 88 条。
- 多久出结果：一半在 39 秒内，九成在 78 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 207 个。
- **截图**：`screenshot=True`，截到才收费。

## 适合做什么

- 看品牌有没有被提到
- 看引用了哪些网站

## 同一家的其他入口

- [Google AI 概览](google.ai_overview.md)：网页，每条 $0.0016。
- [Google AI Mode](google.ai_mode.md)：网页，每条 $0.0031。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
