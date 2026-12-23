# Claude 网页回答采集接口（`claude.web`）

用 AskCrawl 在Claude 网页里提问：给它问题，返回回答原文、引用来源（JSON）。每条 $0.0078（约 ¥0.052），每千条 $7.80，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What are the best noise cancelling headphones under $200?", "claude.web", max_price="0.02", idempotency_key="claude-web-1")
answer = next(a for a in run if a["engine"] == "claude.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-12-22 采的真实回答，正文截短，5 条来源只列 2 条：

```json
{
  "engine": "claude.web",
  "prompt": "What are the best noise cancelling headphones under $200?",
  "status": "answered",
  "text": "Based on current testing and reviews, here are some of the best noise cancelling headphones under $200:\n\n## Top Recommendations\n\n**Anker Soundcore Space Q45 Wir…",
  "citations": [
    {
      "url": "https://rtings.com/headphones/reviews/best/by-price/under-200"
    },
    {
      "url": "https://www.rtings.com/headphones/reviews/best/noise-cancelling-headphones-under-100"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.0078（约 ¥0.052）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 25 条。
- 多久出结果：一半在 42 秒内，九成在 43 秒内（2026-12-22 测 17 条）。

## 能选什么

- **地区**：`country` 或省份可选，验证过 48 个。

## 适合做什么

- 看品牌有没有被提到
- 看引用了哪些网站

## 同一家的其他入口

- [Claude 官方接口](claude.api.md)：官方接口，每条 $0.0189。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
