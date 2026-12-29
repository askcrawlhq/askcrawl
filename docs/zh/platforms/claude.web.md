# Claude 网页回答采集接口（`claude.web`）

用 AskCrawl 在 Claude 网页里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，要取检索词请[换入口](../reference/README.md#来源和检索词)，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0078`（约 ¥0.052），每千条 `$7.80`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "claude.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-12-22 采的真实回答，正文截短，5 条来源只列 2 条：

```json
{
  "engine": "claude.web",
  "prompt": "What are the best noise cancelling headphones under $200?",
  "status": "answered",
  "text": "Based on current testing and reviews, here are some of the best noise cancelling headphones under $200:\n\n## Top Recommendations\n\n**Anker Soundcore Space Q45 Wir…",
  "citations": [
    {
      "position": 1,
      "url": "https://rtings.com/headphones/reviews/best/by-price/under-200",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.rtings.com/headphones/reviews/best/noise-cancelling-headphones-under-100",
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

- 基础版每条 `$0.0078`（约 ¥0.052）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 25 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 42 秒内，九成在 43 秒内（2026-12-22 测 17 条）。

## 能选什么

- **地区**：basic 可选国家 `country`。按 `conditions.actual` 核对，未知留空。

## 适合做什么

- 看品牌有没有被提到

## 同一家的其他入口

- [Claude 官方接口](claude.api.md)：官方接口，每条 `$0.0189`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/claude-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-claude.web) · 2026-12-28 · [English](../../en/platforms/claude.web.md)
