# Copilot 聊天网页回答采集接口（`copilot.web`）

用 AskCrawl 在 Copilot 聊天网页里提问：返回回答原文（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.00415`（约 ¥0.028），每千条 `$4.15`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "copilot.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，5 条来源只列 2 条：

```json
{
  "engine": "copilot.web",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "There isn't one single \"best\" CRM for every small business. The right choice depends on your budget, team size, sales process, and growth plans.\n\nHere are the o…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.eamped.com/best-crm-software-small-business-2026/",
      "title": "Best CRM Software for Small Business 2026: 6 Top Picks Compared - eAmped",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://www.capterra.com/small-business-crm-software/",
      "title": "Best Small Business CRM Software 2026 | Capterra",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.00415`（约 ¥0.028）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 48 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 30 秒内，九成在 84 秒内。

## 能选什么

- **地区**：basic 可选国家 `country`。按 `conditions.actual` 核对，未知留空。

## 适合做什么

- 看品牌有没有被提到

## 同一家的其他入口

- [Bing Copilot 搜索](bing.copilot_search.md)：网页，每条 `$0.0013`。
- [必应国内版 AI 回答](bing_cn.ai_search.md)：网页，每条 `$0.0191`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/copilot-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-copilot.web) · 2026-12-28 · [English](../../en/platforms/copilot.web.md)
