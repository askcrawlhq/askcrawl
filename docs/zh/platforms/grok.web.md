# Grok 网页回答采集接口（`grok.web`）

用 AskCrawl 在 Grok 网页里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.00435`（约 ¥0.029），每千条 `$4.35`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "grok.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，31 条来源只列 2 条：

```json
{
  "engine": "grok.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "There is no single “best” CRM for every small business—it depends on your team size, budget, primary use case (pure sales pipeline vs. marketing + sales + servi…",
  "citations": [
    {
      "position": 1,
      "title": "Best CRM for Small Business 2026: Ranked by Real Use Case - CRM Force",
      "cited": null
    },
    {
      "position": 2,
      "title": "Best CRM Software for Small Business for 2026",
      "cited": null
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
| `citations` | 基础版列出的来源 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.00435`（约 ¥0.029）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 45 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 52 秒内，九成在 64 秒内（2026-12-22 测 10 条）。

## 能选什么

- **地区**：basic 可选国家 `country`。按 `conditions.actual` 核对，未知留空。

## 适合做什么

- 看 AI 搜了哪些词

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/grok-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-grok.web) · 2026-12-28 · [English](../../en/platforms/grok.web.md)
