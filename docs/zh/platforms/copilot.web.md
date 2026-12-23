# Copilot 聊天网页回答采集接口（`copilot.web`）

用 AskCrawl 在Copilot 聊天网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.00415（约 ¥0.028），每千条 $4.15，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "copilot.web", max_price="0.01", idempotency_key="copilot-web-1")
answer = next(a for a in run if a["engine"] == "copilot.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，5 条来源只列 2 条：

```json
{
  "engine": "copilot.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "There isn't one single \"best\" CRM for every small business. The right choice depends on your budget, team size, sales process, and growth plans.\n\nHere are the o…",
  "citations": [
    {
      "url": "https://www.eamped.com/best-crm-software-small-business-2026/",
      "title": "Best CRM Software for Small Business 2026: 6 Top Picks Compared - eAmped",
      "cited": true
    },
    {
      "url": "https://www.capterra.com/small-business-crm-software/",
      "title": "Best Small Business CRM Software 2026 | Capterra",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.00415（约 ¥0.028）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 48 条。
- 多久出结果：一半在 30 秒内，九成在 84 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 241 个。

## 适合做什么

- 看品牌有没有被提到

## 同一家的其他入口

- [Bing Copilot 搜索](bing.copilot_search.md)：网页，每条 $0.0013。
- [必应国内版 AI 回答](bing_cn.ai_search.md)：网页，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
