# 秘塔网页回答采集接口（`metaso.web`）

用 AskCrawl 在秘塔网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0634（约 ¥0.425），每千条 $63.40，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "metaso.web", max_price="0.13", idempotency_key="metaso-web-1")
answer = next(a for a in run if a["engine"] == "metaso.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "metaso.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "我来帮您搜索适合小户型的扫地机器人推荐。让我先搜索相关信息。\n\n根据搜索结果，我为您整理了适合小户型扫地机器人的推荐。以下信息基于多份产品推荐与评测。\n\n## 小户型扫地机器人推荐\n\n我找到了几款专门为小户型设计的机型，按定位梳理如下：\n\n### 🥇 首推：科沃斯地宝 mini\n这是多份2025年度评测一致推荐的\"年度…",
  "citations": [
    {
      "url": "http://k.sina.com.cn/article_1747383115_6826f34b02002uw0c.html",
      "title": "2025年度推荐产品：年度小户型全能扫地机器人科沃斯地宝 mini",
      "site_name": "sina",
      "cited": true
    },
    {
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
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `search_steps` | 每次搜了什么词、搜回了哪些网页 | 比较"搜到了"和"引用了"差在哪 |

## 价格和时间

- 基础版每条 $0.0634（约 ¥0.425）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 多久出结果：一半在 19 秒内，九成在 35 秒内。

## 能选什么

- **深度思考**：`thinking=True`，不加价。

## 适合做什么

- 看每次检索搜回了哪些网页

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
