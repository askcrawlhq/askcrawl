# Google AI 概览回答采集接口（`google.ai_overview`）

用 AskCrawl 在Google AI 概览里提问：给它问题，返回回答原文、引用来源（JSON）。每条 $0.0016（约 ¥0.011），每千条 $1.60，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "google.ai_overview", max_price="0.01", idempotency_key="google-ai-overview-1")
answer = next(a for a in run if a["engine"] == "google.ai_overview")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，6 条来源只列 2 条：

```json
{
  "engine": "google.ai_overview",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "The \"best\" CRM for a small business depends on your budget, team size, and sales workflow, with top contenders including **Zoho CRM**, **Bigin by Zoho**, **HubS…",
  "citations": [
    {
      "url": "https://www.reddit.com/r/CRM/comments/1e5141p/best_and_inexpensive_crm_for_small_business"
    },
    {
      "url": "https://www.uschamber.com/co/start/strategy/low-cost-crm-tools"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.0016（约 ¥0.011），完整版每条 $0.0047（约 ¥0.031），字段更多。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 125 条。
- 多久出结果：一半在 37 秒内，九成在 57 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 48 个。

## 适合做什么

- 看 AI 概览引用了谁
- 完整版同时看自然排名
- 看各州、各城市推荐了谁

## 同一家的其他入口

- [Gemini 网页](gemini.web.md)：网页，每条 $0.00225。
- [Google AI Mode](google.ai_mode.md)：网页，每条 $0.0031。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
