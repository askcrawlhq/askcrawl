# Bing Copilot 搜索回答采集接口（`bing.copilot_search`）

用 AskCrawl 在Bing Copilot 搜索里提问：给它问题，返回回答原文、引用来源（JSON）。每条 $0.0013（约 ¥0.009），每千条 $1.30，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("What is the best CRM software for small businesses?", "bing.copilot_search", max_price="0.01", idempotency_key="bing-copilot-search-1")
answer = next(a for a in run if a["engine"] == "bing.copilot_search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

真实回答，正文截短，7 条来源只列 2 条：

```json
{
  "engine": "bing.copilot_search",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "The best overall CRM for most small businesses is Zoho CRM, thanks to its strong feature set, affordability, and integrations, but the ideal choice depends on w…",
  "citations": [
    {
      "url": "https://www.saasworthy.com/blog/best-crm-software-for-small-business",
      "title": "10 Best CRM Software for Small Businesses in 2026 - SaaSworthy"
    },
    {
      "url": "https://www.forbes.com/advisor/business/software/best-crm-small-business/",
      "title": "10 Best Small Business CRM Software Of 2026 - Forbes"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.0013（约 ¥0.009），完整版每条 $0.0047（约 ¥0.031），字段更多。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 153 条。
- 多久出结果：一半在 11 秒内，九成在 17 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 241 个。
- **截图**：`screenshot=True`（完整版），截到才收费。

## 适合做什么

- 看引用了哪些网站
- 完整版看各国、美国各州引用了谁

## 同一家的其他入口

- [Copilot 聊天网页](copilot.web.md)：网页，每条 $0.00415。
- [必应国内版 AI 回答](bing_cn.ai_search.md)：网页，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
