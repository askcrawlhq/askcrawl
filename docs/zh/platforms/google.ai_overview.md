# Google AI 概览回答采集接口（`google.ai_overview`）

用 AskCrawl 在 Google AI 概览里提问：返回回答原文（JSON）。基础版列出来源，完整版才标明引用，要取检索词请[换入口](../reference/README.md#来源和检索词)，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0016`（约 ¥0.011），每千条 `$1.60`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "google.ai_overview")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，6 条来源只列 2 条：

```json
{
  "engine": "google.ai_overview",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "The \"best\" CRM for a small business depends on your budget, team size, and sales workflow, with top contenders including **Zoho CRM**, **Bigin by Zoho**, **HubS…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.reddit.com/r/CRM/comments/1e5141p/best_and_inexpensive_crm_for_small_business",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.uschamber.com/co/start/strategy/low-cost-crm-tools",
      "cited": null
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 基础版列出的来源 | 按网址对照原文 |

仅完整版有引用标记。基础版用没用上记未知。逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0016`（约 ¥0.011），完整版每条 `$0.0047`（约 ¥0.031），字段组合见[按字段查](../reference/README.md)。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 125 条。
- 拒答或没出现概览（`no_answer`）也按所选档位收费，采集失败（`failed`）不收费。
- 多久出结果：一半在 37 秒内，九成在 57 秒内。

## 能选什么

- **地区**：basic 可选国家 `country` 可选州 可选城市 / full 可选国家 `country`。按 `conditions.actual` 核对，未知留空。

## 适合做什么

- 完整版同时看自然排名
- 看各州、各城市推荐了谁

## 同一家的其他入口

- [Gemini 网页](gemini.web.md)：网页，每条 `$0.00225`。
- [Google AI Mode](google.ai_mode.md)：网页，每条 `$0.0031`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/google-ai-overview/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-google.ai_overview) · 2026-12-28 · [English](../../en/platforms/google.ai_overview.md)
