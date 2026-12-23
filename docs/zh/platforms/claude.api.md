# Claude 官方接口回答采集接口（`claude.api`）

用 AskCrawl 在Claude 官方接口里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0189（约 ¥0.127），每千条 $18.90，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "claude.api", max_price="0.04", idempotency_key="claude-api-1")
answer = next(a for a in run if a["engine"] == "claude.api")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "claude.api",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "I'll look up current recommendations to give you an up-to-date answer.There's no single best CRM for everyone, but several options come up consistently in 2026 …",
  "citations": [
    {
      "url": "https://www.techradar.com/uk/news/software/-devices-based-around-software-we-can-t-control-it-s-terrifying-1206500",
      "title": "Best small business CRM of 2026",
      "cited": true
    },
    {
      "url": "https://ones.com/blog/top-10-crm-software-picks-for-small-business-2026/",
      "title": "Top 10 CRM Software Picks for Small Business [2026]",
      "cited": true
    }
  ],
  "search_queries": [
    "best CRM software for small businesses 2026"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

## 价格和时间

- 基础版每条 $0.0189（约 ¥0.127）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在 7 秒内，九成在 8 秒内。

## 适合做什么

- 看 AI 搜了哪些词
- 看引用了哪些网站

## 同一家的其他入口

- [Claude 网页](claude.web.md)：网页，每条 $0.0078。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
