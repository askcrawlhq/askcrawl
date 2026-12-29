# Gemini 网页回答采集接口（`gemini.web`）

用 AskCrawl 在 Gemini 网页里提问：返回回答原文（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.00225`（约 ¥0.015），每千条 `$2.25`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "gemini.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "gemini.web",
  "prompt": "What are the best noise cancelling headphones under $200?",
  "status": "answered",
  "text": "The Sony ULT Wear and Sennheiser Accentum Plus are the strongest overall noise-cancelling headphones under $200, depending on whether you prioritize heavy bass …",
  "citations": [
    {
      "position": 1,
      "url": "https://www.techradar.com/audio/headphones/the-best-noise-cancelling-headphones",
      "title": "The best noise cancelling headphones for all budgets ... - TechRadar",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://recordingnow.com/blog/best-noise-cancelling-headphones-under-100/",
      "title": "Best Noise Cancelling Over-Ear Headphones under $100 (2026)",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |
| `places` | 回答里列出的门店、餐厅、酒店：店名、地址、电话、评分、营业状态和坐标 | 问“附近哪家好”，看自己的店在不在里面、排第几 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.00225`（约 ¥0.015）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 88 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 39 秒内，九成在 78 秒内。

## 能选什么

- **地区**：basic 可选国家 `country` 可选州。按 `conditions.actual` 核对，未知留空。
- **截图**：基础版，用 `screenshot=True` 请求截图。截到才另收 `$0.0005`。仅加图时每条最高 `$0.00275`。

## 适合做什么

- 找到提及品牌的原句，再从来源中筛出有引用标记的网址

## 同一家的其他入口

- [Google AI 概览](google.ai_overview.md)：网页，每条 `$0.0016`。
- [Google AI Mode](google.ai_mode.md)：网页，每条 `$0.0031`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/brand-in-chatgpt-gemini.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/gemini-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-gemini.web) · 2026-12-28 · [English](../../en/platforms/gemini.web.md)
