# Kimi App 回答采集接口（`kimi.app`）

用 AskCrawl 在 Kimi App 里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "kimi.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-12-22 采的真实回答，正文截短，29 条来源只列 2 条：

```json
{
  "engine": "kimi.app",
  "prompt": "2026 年 12 月新上市的降噪耳机有哪些？",
  "status": "answered",
  "text": "我来搜索2026年12月新上市的降噪耳机信息。\n\n根据搜索结果，2026年12月新上市的降噪耳机信息如下：\n\n## 2026年12月新上市的降噪耳机\n\n### 1. **Grado Signature S350**（12月即日上市）\n- **类型**：有线开放式头戴耳机\n- **价格**：695美元\n- **特点**：…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.gearpatrol.com/audio/best-new-noise-canceling-headphones-2026-december-update/",
      "title": "The Best New Noise-Canceling Headphones of 2026 (Updated)",
      "site_name": "Gear Patrol",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://sz.ifeng.com/c/8ysaRRij41x",
      "title": "一千块左右买什么降噪耳机好：2026年12月按到手价、降噪深度、单次续航与延迟这四项参数对照",
      "site_name": "凤凰网深圳",
      "cited": false
    }
  ],
  "search_queries": [
    "2026年12月 新上市 降噪耳机",
    "2026 December new noise cancelling headphones release"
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
- 多久出结果：一半在约 2 分钟内，九成在约 3 分钟内（2026-12-22 测 11 条）。

## 能选什么

- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看品牌有没有被提到
- 看 App 和网页的差别

## 同一家的其他入口

- [Kimi 网页](kimi.web.md)：网页，每条 `$0.0191`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/kimi-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-kimi.app) · 2026-12-28 · [English](../../en/platforms/kimi.app.md)
