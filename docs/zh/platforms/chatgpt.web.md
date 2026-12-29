# ChatGPT 网页回答采集接口（`chatgpt.web`）

用 AskCrawl 在 ChatGPT 网页里提问：返回回答原文、商品卡（JSON）。可区分引用和仅列出，可取检索词，完整版可选截图。基础版每条 `$0.0018`（约 ¥0.012），每千条 `$1.80`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "chatgpt.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "chatgpt.web",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "The best running shoes for flat feet are generally **stability running shoes with a wide, supportive base, comfortable cushioning, and enough room through the m…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.runnersworld.com/gear/a25750345/running-shoes-flat-feet/",
      "title": "The 9 Best Running Shoes for Flat Feet in 2026",
      "site_name": "Shoes for Flat-Footed Runners",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://runrepeat.com/guides/best-flat-feet-running-shoes",
      "title": "7 Best Running Shoes For Flat Feet in 2026",
      "site_name": "RunRepeat",
      "cited": true
    }
  ],
  "search_queries": [
    "best running shoes for flat feet stability shoes guide 2026"
  ],
  "products": [
    {
      "title": "ASICS GEL-KAYANO 33"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `entities` | 平台标出的品牌、商品等名称和类别 | 少做一步识别 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |
| `places` | 回答里列出的门店、餐厅、酒店：店名、地址、电话、评分、营业状态和坐标 | 问“附近哪家好”，看自己的店在不在里面、排第几 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0018`（约 ¥0.012），完整版每条 `$0.00225`（约 ¥0.015），字段组合见[按字段查](../reference/README.md)。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 111 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 37 秒内，九成在 67 秒内。

## 能选什么

- 完整版采集手机网页，和基础版分开统计。
- **地区**：basic 可选国家 `country` / full 可选国家 `country` 可选州。按 `conditions.actual` 核对，未知留空。
- **截图**：仅完整版（`tier="full"`），用 `screenshot=True` 请求截图。截到才另收 `$0.0005`。仅加图时每条最高 `$0.00275`。

## 适合做什么

- 看品牌有没有被提到
- 看 AI 搜了哪些词
- 看推荐了哪些商品和卖家

[查看同平台的操作和输出](../answers/brand-in-chatgpt-gemini.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/chatgpt-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-chatgpt.web) · 2026-12-28 · [English](../../en/platforms/chatgpt.web.md)
