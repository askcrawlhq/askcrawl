# 元宝网页回答采集接口（`yuanbao.web`）

用 AskCrawl 在元宝网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、商品卡（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("扁平足适合穿什么跑步鞋？", "yuanbao.web", max_price="0.04", idempotency_key="yuanbao-web-1")
answer = next(a for a in run if a["engine"] == "yuanbao.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，32 条来源只列 2 条：

```json
{
  "engine": "yuanbao.web",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步时容易**过度内旋**（脚踝向内塌），选跑鞋的核心是**支撑稳、后跟牢、鞋底不塌**。优先选带有内侧高密度支撑的稳定型跑鞋，避开一踩就陷的纯软底鞋。按日常慢跑和长距离训练为你挑选了几款口碑不错的代表款：\n\n## 一、日常慢跑与入门\n\n### 1. 索康尼 GUIDE 向导 17（首选，性价比高）\n\n- **支…",
  "citations": [
    {
      "url": "https://bhca.org.cn/home/news/new?id=1521",
      "title": "选对鞋,走稳路:高弓足与扁平足的鞋具科学选择指南",
      "site_name": "北京保护健康协会官网",
      "cited": true
    },
    {
      "url": "https://m.39.net/bj/a_8030510.html",
      "title": "平足选鞋有讲究!到底要穿什么跑鞋才合适",
      "site_name": "39健康网",
      "cited": true
    }
  ],
  "products": [
    {
      "title": "SAUCONY GUIDE 向导 17",
      "price_text": "511",
      "seller": "Saucony官方奥莱旗舰店",
      "platform": "jd",
      "url": "https://item.jd.com/10232052851230.html"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在约 2 分钟内，九成在约 4 分钟内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **深度思考**：`thinking=True`，用上了才加 $0.0191。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看推荐了哪些商品
- 看引用来源和视频

## 同一家的其他入口

- [元宝 App](yuanbao.app.md)：手机 App，每条 $0.0191。
- [微信搜一搜 AI](wechat.ai_search.md)：手机 App，每条 $0.2113。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
