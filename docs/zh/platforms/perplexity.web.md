# Perplexity 网页回答采集接口（`perplexity.web`）

用 AskCrawl 在Perplexity 网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0032（约 ¥0.021），每千条 $3.20，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "perplexity.web", max_price="0.01", idempotency_key="perplexity-web-1")
answer = next(a for a in run if a["engine"] == "perplexity.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "perplexity.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "For most small businesses, HubSpot CRM is a strong all-around choice because it’s easy to adopt, has a useful free plan, and covers contact and sales-pipeline m…",
  "citations": [
    {
      "url": "https://toolrankers.com/best/crm-software/",
      "title": "Best CRM for Small Businesses (2026) | ToolRankers",
      "cited": true
    },
    {
      "url": "https://fitsmallbusiness.com/best-crm-for-small-business/",
      "title": "9 Best CRM for Small Bus…",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |

## 价格和时间

- 基础版每条 $0.0032（约 ¥0.021）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 62 条。
- 多久出结果：一半在 48 秒内，九成在约 2 分钟内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 241 个。

## 适合做什么

- 看引用了哪些网站
- 收集推荐追问

## 同一家的其他入口

- [Perplexity 官方接口](perplexity.api.md)：官方接口，每条 $0.0092。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
