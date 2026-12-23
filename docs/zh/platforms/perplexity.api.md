# Perplexity 官方接口回答采集接口（`perplexity.api`）

用 AskCrawl 在Perplexity 官方接口里提问：给它问题，返回回答原文、引用来源（JSON）。每条 $0.0092（约 ¥0.062），每千条 $9.20，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "perplexity.api", max_price="0.02", idempotency_key="perplexity-api-1")
answer = next(a for a in run if a["engine"] == "perplexity.api")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "perplexity.api",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "**HubSpot CRM is the best default choice for most small businesses** because it is easy to use, offers a capable free plan, and combines contact management, sal…",
  "citations": [
    {
      "url": "https://www.pcmag.com/picks/the-best-small-business-crm-software",
      "title": "The Best Small Business CRM Software We've Tested for 2026"
    },
    {
      "url": "https://zapier.com/blog/best-crms-for-small-business/",
      "title": "The 11 Best CRMs for Small Business in 2026"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.0092（约 ¥0.062）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 21 条。
- 多久出结果：一半在 4 秒内，九成在 5 秒内。

## 适合做什么

- 和网页结果对照

## 同一家的其他入口

- [Perplexity 网页](perplexity.web.md)：网页，每条 $0.0032。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
