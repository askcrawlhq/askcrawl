# Perplexity 官方接口回答采集接口（`perplexity.api`）

用 AskCrawl 在 Perplexity 官方接口里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，要取检索词请[换入口](../reference/README.md#来源和检索词)，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0092`（约 ¥0.062），每千条 `$9.20`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "perplexity.api")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "perplexity.api",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "**HubSpot CRM is the best default choice for most small businesses** because it is easy to use, offers a capable free plan, and combines contact management, sal…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.pcmag.com/picks/the-best-small-business-crm-software",
      "title": "The Best Small Business CRM Software We've Tested for 2026",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://zapier.com/blog/best-crms-for-small-business/",
      "title": "The 11 Best CRMs for Small Business in 2026",
      "cited": null
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 基础版列出的来源 | 按网址对照原文 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.0092`（约 ¥0.062）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 21 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 4 秒内，九成在 5 秒内。

## 适合做什么

- 和网页结果对照

## 同一家的其他入口

- [Perplexity 网页](perplexity.web.md)：网页，每条 `$0.0032`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/perplexity-api/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-perplexity.api) · 2026-12-28 · [English](../../en/platforms/perplexity.api.md)
