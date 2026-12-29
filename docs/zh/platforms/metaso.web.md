# 秘塔网页回答采集接口（`metaso.web`）

用 AskCrawl 在秘塔网页里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0634`（约 ¥0.425），每千条 `$63.40`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "metaso.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "metaso.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "我来帮您搜索适合小户型的扫地机器人推荐。让我先搜索相关信息。\n\n根据搜索结果，我为您整理了适合小户型扫地机器人的推荐。以下信息基于多份产品推荐与评测。\n\n## 小户型扫地机器人推荐\n\n我找到了几款专门为小户型设计的机型，按定位梳理如下：\n\n### 🥇 首推：科沃斯地宝 mini\n这是多份2025年度评测一致推荐的\"年度…",
  "citations": [
    {
      "position": 1,
      "url": "http://k.sina.com.cn/article_1747383115_6826f34b02002uw0c.html",
      "title": "2025年度推荐产品：年度小户型全能扫地机器人科沃斯地宝 mini",
      "site_name": "sina",
      "cited": true
    },
    {
      "position": 2,
      "url": "https://view.inews.qq.com/a/20251212A0705K00",
      "title": "2025年度推荐产品",
      "site_name": "tencent_news",
      "cited": true
    }
  ],
  "search_queries": [
    "适合小户型的扫地机器人推荐2025"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `search_steps` | 每次搜了什么词、搜回了哪些网页 | 比较"搜到了"和"引用了"差在哪 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0634`（约 ¥0.425）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。基础版已超出单条上限，采自己的题需先充值。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 19 秒内，九成在 35 秒内。

## 能选什么

- 平台分享链接随回答提供，读 `evidence.share_url`。
- **深度思考**：`thinking=True`，不加价。

## 适合做什么

- 看每次检索搜回了哪些网页

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/metaso-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-metaso.web) · 2026-12-28 · [English](../../en/platforms/metaso.web.md)
