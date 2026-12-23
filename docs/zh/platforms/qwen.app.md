# 千问 App 回答采集接口（`qwen.app`）

用 AskCrawl 在千问 App 里提问：给它问题，返回回答原文、商品卡（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("敏感肌用什么防晒霜比较好？", "qwen.app", max_price="0.04", idempotency_key="qwen-app-1")
answer = next(a for a in run if a["engine"] == "qwen.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短：

```json
{
  "engine": "qwen.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌挑防晒，核心就一条：**先看防晒剂类型，再看成分表干不干净**。我先帮你查一下现在在售的靠谱款。\n\n\n敏感肌挑防晒，逻辑其实很窄，抓住这几点基本不会踩雷：\n\n- **防晒剂类型是第一位**：认准**氧化锌、二氧化钛**这类纯物理防晒剂，它们只在皮肤表面成膜反射紫外线、不被吸收，是皮肤科公认的敏感肌、医美术后首选；…",
  "products": [
    {
      "title": "芳珂防紫外线防晒霜孕妇可用",
      "price_text": "115.5",
      "seller": "万宁官方海外旗舰店",
      "platform": "taobao",
      "url": "http://a.m.taobao.com/i668973062457.htm?&ttid=201200%40qwen_iphone_10.4.0&sid=57c34c780597c88cd337678900ba633e"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在 96 秒内，九成在约 6 分钟内。

## 能选什么

- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看淘宝商品

## 同一家的其他入口

- [千问网页](qwen.web.md)：网页，每条 $0.00625。
- [千问网页（可截图）](qwen.web_screenshot.md)：网页，每条 $0.0191。
- [夸克搜索](quark.search.md)：网页，每条 $0.0191。
- [夸克对话网页](quark.chat.md)：网页，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
