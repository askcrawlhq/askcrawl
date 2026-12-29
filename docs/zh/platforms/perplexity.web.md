# Perplexity 网页回答采集接口（`perplexity.web`）

用 AskCrawl 在 Perplexity 网页里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0032`（约 ¥0.021），每千条 `$3.20`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "perplexity.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "perplexity.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "For most small businesses, HubSpot CRM is a strong all-around choice because it’s easy to adopt, has a useful free plan, and covers contact and sales-pipeline m…",
  "citations": [
    {
      "position": 1,
      "url": "https://toolrankers.com/best/crm-software/",
      "title": "Best CRM for Small Businesses (2026) | ToolRankers",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://fitsmallbusiness.com/best-crm-for-small-business/",
      "title": "9 Best CRM for Small Bus…",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0032`（约 ¥0.021）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 62 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 48 秒内，九成在约 2 分钟内。

## 能选什么

- **地区**：basic 可选国家 `country`。按 `conditions.actual` 核对，未知留空。

## 适合做什么

- 统计每个域名在多少条回答中被明确引用
- 从建议追问中挑出下一轮要测的问题

## 同一家的其他入口

- [Perplexity 官方接口](perplexity.api.md)：官方接口，每条 `$0.0092`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/perplexity-answers-and-sources.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/perplexity-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-perplexity.web) · 2026-12-28 · [English](../../en/platforms/perplexity.web.md)
