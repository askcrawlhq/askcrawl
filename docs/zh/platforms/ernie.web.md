# 文心网页回答采集接口（`ernie.web`）

用 AskCrawl 在文心网页里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，完整版可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0021`（约 ¥0.014），每千条 `$2.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "ernie.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，21 条来源只列 2 条：

```json
{
  "engine": "ernie.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "**小户型首选科沃斯T80S**，8.6cm超薄机身能钻沙发床底，扫拖洗烘全自动，是50-80㎡最省心的选择。\n\n### 🏠 按面积分档推荐\n\n- **50㎡以下**：优先考虑手持洗地机，手动推一遍约10分钟，比扫地机更快更彻底。\n- **50-80㎡**：选**水箱版**扫地机，省下上下水套件费用约**500-800…",
  "citations": [
    {
      "position": 1,
      "cited": null
    },
    {
      "position": 2,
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

- 基础版每条 `$0.0021`（约 ¥0.014），完整版每条 `$0.00625`（约 ¥0.042），字段组合见[按字段查](../reference/README.md)。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 95 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 37 秒内，九成在 44 秒内。

## 适合做什么

- 完整版看检索词、追问和商品

## 同一家的其他入口

- [文心网页（可截图）](ernie.web_screenshot.md)：网页，每条 `$0.0191`。
- [百度 AI 搜索](baidu.ai_search.md)：网页，每条 `$0.00625`。
- [文心 App](ernie.app.md)：手机 App，每条 `$0.0221`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/ernie-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-ernie.web) · 2026-12-28 · [English](../../en/platforms/ernie.web.md)
