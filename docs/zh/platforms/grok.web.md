# Grok 网页回答采集接口（`grok.web`）

用 AskCrawl 在Grok 网页里提问：给它问题，返回回答原文、引用来源、AI 搜过的词（JSON）。每条 $0.00435（约 ¥0.029），每千条 $4.35，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "grok.web", max_price="0.01", idempotency_key="grok-web-1")
answer = next(a for a in run if a["engine"] == "grok.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，31 条来源只列 2 条：

```json
{
  "engine": "grok.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "There is no single “best” CRM for every small business—it depends on your team size, budget, primary use case (pure sales pipeline vs. marketing + sales + servi…",
  "citations": [
    {
      "url": "https://www.thecrmforce.com/blog/best-crm-small-business-2026/",
      "title": "Best CRM for Small Business 2026: Ranked by Real Use Case - CRM Force"
    },
    {
      "url": "https://dev.saasworthy.com/list/crm-software-for-small-business?page=1",
      "title": "Best CRM Software for Small Business for 2026"
    }
  ],
  "search_queries": [
    "best CRM software for small businesses 2026",
    "best CRM for small business comparison HubSpot Zoho Pipedrive Salesforce",
    "HubSpot CRM vs Zoho CRM vs Pipedrive for small businesses"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |

## 价格和时间

- 基础版每条 $0.00435（约 ¥0.029）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 45 条。
- 多久出结果：一半在 52 秒内，九成在 64 秒内（2026-12-22 测 10 条）。

## 能选什么

- **地区**：`country` 或省份可选，验证过 241 个。

## 适合做什么

- 看 AI 搜了哪些词

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
