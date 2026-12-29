# Kimi 网页回答采集接口（`kimi.web`）

用 AskCrawl 在 Kimi 网页里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "kimi.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-12-22 采的真实回答，正文截短，26 条来源只列 2 条：

```json
{
  "engine": "kimi.web",
  "prompt": "2026 年 12 月新上市的降噪耳机有哪些？",
  "status": "answered",
  "text": "我来帮你搜索2026年12月新上市的降噪耳机信息。\n\n根据搜索结果，2026年12月新上市或即将上市的降噪耳机信息如下：\n\n## 2026年12月新上市降噪耳机\n\n### 1. **Nothing Ear (note)** — 12月8日发布\n- 真无线降噪耳机，支持LDAC、空间音频和自适应ANC\n- 续航最长38小…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.canada.ca/en/canadian-heritage/corporate/accessibility/reports/progress-feedback-report-2026.html",
      "title": "Canadian Heritage (PCH) Accessibility Progress and Feedback Report 2026",
      "site_name": "加拿大政府官网",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://finance.yahoo.com/news/anker-innovations-unveils-next-generation-150000508.html",
      "title": "Anker Innovations Unveils Next-Generation Consumer Tech at MWC 2026",
      "site_name": "Yahoo Finance",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年12月 新上市 降噪耳机",
    "2026 December new noise cancelling headphones launch"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在约 2 分钟内，九成在约 2 分钟内（2026-12-22 测 43 条）。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看品牌有没有被提到
- 比较各省的回答

## 同一家的其他入口

- [Kimi App](kimi.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/kimi-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-kimi.web) · 2026-12-28 · [English](../../en/platforms/kimi.web.md)
