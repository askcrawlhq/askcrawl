# Claude 官方接口回答采集接口（`claude.api`）

用 AskCrawl 在 Claude 官方接口里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0189`（约 ¥0.127），每千条 `$18.90`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "claude.api")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "claude.api",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "I'll look up current recommendations to give you an up-to-date answer.There's no single best CRM for everyone, but several options come up consistently in 2026 …",
  "citations": [
    {
      "position": 1,
      "url": "https://www.techradar.com/uk/news/software/-devices-based-around-software-we-can-t-control-it-s-terrifying-1206500",
      "title": "Best small business CRM of 2026",
      "cited": true
    },
    {
      "position": 2,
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
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0189`（约 ¥0.127）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 7 秒内，九成在 8 秒内。

## 适合做什么

- 把检索词与原问题并排，核对 Claude 补充了哪些条件
- 按 `cited` 分组，导出明确引用的网址

## 同一家的其他入口

- [Claude 网页](claude.web.md)：网页，每条 `$0.0078`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/claude-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-claude.api) · 2026-12-28 · [English](../../en/platforms/claude.api.md)
