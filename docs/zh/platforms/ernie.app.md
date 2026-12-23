# 文心 App 回答采集接口（`ernie.app`）

用 AskCrawl 在文心 App 里提问：给它问题，返回回答原文、引用来源、商品卡（JSON）。每条 $0.0221（约 ¥0.148），每千条 $22.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("敏感肌用什么防晒霜比较好？", "ernie.app", max_price="0.05", idempotency_key="ernie-app-1")
answer = next(a for a in run if a["engine"] == "ernie.app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，14 条来源只列 2 条：

```json
{
  "engine": "ernie.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "**敏感肌首选纯物理或无酒精配方，安耐晒粉金瓶、薇诺娜、芳珂口碑最稳**。\n\n### 🧴 按需求选：4款高口碑敏感肌防晒\n\n- **安耐晒 亲肤型防晒乳 粉金瓶**：**无酒精高倍防晒**，上脸温和不刺激，**普通洗面奶即可洗净**。\n- **薇诺娜 时光修护防晒乳**：**高倍防晒兼修护**，涂完不泛白，素颜出门自然…",
  "citations": [
    {
      "url": "http://baijiahao.baidu.com/s?id=1883084837909317835&wfr=spider&for=pc",
      "title": "后悔没早用！哪个牌子防晒霜最好用又便宜？口碑十大好用又平价防晒霜护肤党种草指南",
      "site_name": "百家号"
    },
    {
      "url": "https://baijiahao.baidu.com/s?id=1883165732598322075&wfr=spider&for=pc",
      "title": "薇诺娜防晒霜值得买吗？2026年热门推荐的三款高性价比防晒霜，效果如何，敏感肌也能放心使用！",
      "site_name": "百家号"
    }
  ],
  "products": [
    {
      "title": "薇诺娜【外防内养】时光修护防晒乳50g SPF50+PA++++抵御光老紧致抗皱 时光修护防晒乳50g *1支",
      "price_text": "100",
      "seller": "薇美护肤品小店",
      "platform": "jd",
      "url": "https://item.jd.com/10111344646735.html"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |

## 价格和时间

- 基础版每条 $0.0221（约 ¥0.148）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 9 条。
- 多久出结果：一半在 72 秒内，九成在约 29 分钟内。

## 能选什么

- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看京东商品
- 收集推荐追问

## 同一家的其他入口

- [文心网页](ernie.web.md)：网页，每条 $0.0021。
- [文心网页（可截图）](ernie.web_screenshot.md)：网页，每条 $0.0191。
- [百度 AI 搜索](baidu.ai_search.md)：网页，每条 $0.00625。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
