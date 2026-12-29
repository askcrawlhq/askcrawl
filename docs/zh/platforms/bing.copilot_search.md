# Bing Copilot 搜索回答采集接口（`bing.copilot_search`）

用 AskCrawl 在 Bing Copilot 搜索里提问：返回回答原文（JSON）。基础版列出来源，完整版才标明引用，要取检索词请[换入口](../reference/README.md#来源和检索词)，完整版可选截图。基础版每条 `$0.0013`（约 ¥0.009），每千条 `$1.30`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "bing.copilot_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。真实回答，正文截短，7 条来源只列 2 条：

```json
{
  "engine": "bing.copilot_search",
  "prompt": "What is the best CRM software for small businesses?",
  "status": "answered",
  "text": "The best overall CRM for most small businesses is Zoho CRM, thanks to its strong feature set, affordability, and integrations, but the ideal choice depends on w…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.saasworthy.com/blog/best-crm-software-for-small-business",
      "title": "10 Best CRM Software for Small Businesses in 2026 - SaaSworthy",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.forbes.com/advisor/business/software/best-crm-small-business/",
      "title": "10 Best Small Business CRM Software Of 2026 - Forbes",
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

- 基础版每条 `$0.0013`（约 ¥0.009），完整版每条 `$0.0047`（约 ¥0.031），字段组合见[按字段查](../reference/README.md)。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 153 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 11 秒内，九成在 17 秒内。

## 能选什么

- **地区**：basic 固定国家 US / full 可选国家 `country` 可选州。按 `conditions.actual` 核对，未知留空。
- **截图**：仅完整版（`tier="full"`），用 `screenshot=True` 请求截图。截到才另收 `$0.0005`。仅加图时每条最高 `$0.0052`。

## 同一家的其他入口

- [Copilot 聊天网页](copilot.web.md)：网页，每条 `$0.00415`。
- [必应国内版 AI 回答](bing_cn.ai_search.md)：网页，每条 `$0.0191`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/bing-copilot-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-bing.copilot_search) · 2026-12-28 · [English](../../en/platforms/bing.copilot_search.md)
