# Meta AI 网页回答采集接口（`meta_ai.web`）

用 AskCrawl 在 Meta AI 网页里提问：返回回答原文、商品卡（JSON）。可区分引用和仅列出，可取检索词，完整版可选截图。基础版每条 `$0.00375`（约 ¥0.025），每千条 `$3.75`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "meta_ai.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，18 条来源只列 2 条：

```json
{
  "engine": "meta_ai.web",
  "prompt": "Which running shoes are best for flat feet?",
  "status": "answered",
  "text": "For flat feet, look for stability shoes, not just soft neutral shoes. They guide your foot so it doesn't roll inward too much, which is what usually causes arch…",
  "citations": [
    {
      "position": 1,
      "title": "Best Running Shoes for Flat Feet 2026",
      "site_name": "fit2run.com",
      "cited": true
    },
    {
      "position": 2,
      "title": "Men's Gaviota 6",
      "site_name": "HOKA",
      "cited": true
    }
  ],
  "search_queries": [
    "best running shoes flat feet 2026 stability arch support"
  ],
  "products": [
    {
      "title": "Brooks Adrenaline GTS 25 Running Shoe - Men's",
      "price_text": "$109.95"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.00375`（约 ¥0.025），完整版每条 `$0.00375`（约 ¥0.025），字段组合见[按字段查](../reference/README.md)。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 53 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 28 秒内，九成在 39 秒内。

## 能选什么

- **地区**：basic 固定国家 US / full 可选国家 `country` 可选州。按 `conditions.actual` 核对，未知留空。
- **截图**：仅完整版（`tier="full"`），用 `screenshot=True` 请求截图。截到才另收 `$0.0005`。仅加图时每条最高 `$0.00425`。

## 适合做什么

- 对照检索词和回答原文，找出品牌对应的 Instagram 账号
- 用完整版核对推荐门店

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/meta-ai-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-meta_ai.web) · 2026-12-28 · [English](../../en/platforms/meta_ai.web.md)
