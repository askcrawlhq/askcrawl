# Kimi App 回答采集接口（`kimi.app`）

用 AskCrawl 在Kimi App 里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("2026 年 12 月新上市的降噪耳机有哪些？", "kimi.app", max_price="0.04", idempotency_key="kimi-app-1")
answer = next(a for a in run if a["engine"] == "kimi.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-12-22 采的真实回答，正文截短，29 条来源只列 2 条：

```json
{
  "engine": "kimi.app",
  "prompt": "2026 年 12 月新上市的降噪耳机有哪些？",
  "status": "answered",
  "text": "我来搜索2026年12月新上市的降噪耳机信息。\n\n根据搜索结果，2026年12月新上市的降噪耳机信息如下：\n\n## 2026年12月新上市的降噪耳机\n\n### 1. **Grado Signature S350**（12月即日上市）\n- **类型**：有线开放式头戴耳机\n- **价格**：695美元\n- **特点**：…",
  "citations": [
    {
      "url": "https://zhangdama.smzdm.com/top_chat/fb2edcd782f57e0ae810f408689db599/",
      "title": "耳机头戴式新品资讯",
      "site_name": "什么值得买",
      "cited": true
    },
    {
      "url": "http://www.cheari.com/npage.html?id=33232",
      "title": "降噪和音质都还不错的耳机有吗，2026年12月按275%和990kbps两条线核-环球家电网",
      "site_name": "环球家电网",
      "cited": true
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
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在约 2 分钟内，九成在约 3 分钟内（2026-12-22 测 11 条）。

## 能选什么

- **深度思考**：`thinking=True`，用上了才加 $0.0191。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看品牌有没有被提到
- 看 App 和网页的差别

## 同一家的其他入口

- [Kimi 网页](kimi.web.md)：网页，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
