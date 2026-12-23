# 豆包网页回答采集接口（`doubao.web`）

用 AskCrawl 在豆包网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词、商品卡（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("中小企业用什么CRM软件比较好？", "doubao.web", max_price="0.04", idempotency_key="doubao-web-1")
answer = next(a for a in run if a["engine"] == "doubao.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，12 条来源只列 2 条：

```json
{
  "engine": "doubao.web",
  "prompt": "中小企业用什么CRM软件比较好？",
  "status": "answered",
  "text": "# 中小企业CRM推荐（国内SaaS为主，优先轻量、低成本、开箱即用）\n> 一句话选型原则：**小微企业优先SaaS云版本，不用自建服务器；销售团队小先试用免费版；工贸/有进销存需求，优先选能和订单库存打通的；在用金蝶/用友ERP，直接选同厂商CRM，数据打通最省事**\n\n## ✅ 国内主流CRM（最适合国内中小企业）…",
  "citations": [
    {
      "url": "https://www.iesdouyin.com/share/video/7676408226384071988",
      "title": "还在纠结 CRM 客户管理系统怎么选？。一张表帮你对比市面上主流 6 款 CRM，不同行业直接抄作业！\n👉橙子 CRM，主打中小企业销售，批发零售、教培、线下门店、房产都能用。性价比高，上手简单，多平",
      "site_name": "抖音",
      "cited": false
    },
    {
      "url": "https://www.iesdouyin.com/share/video/7701912483367243017",
      "title": "10款CRM横向对比，中小企业怎么选。选CRM，先看业务是否匹配，再看功能多少。\n\n这篇用两张对比表，整理10款CRM的市场定位、核心能力、突出优势、适用场景与选型提示，供中小企业对照参考。\n\n如果你",
      "site_name": "抖音",
      "cited": false
    }
  ],
  "search_queries": [
    "中小企业CRM软件推荐 2026",
    "中小企业CRM对比 便宜好用",
    "中小企业CRM软件怎么选"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在约 2 分钟内，九成在约 8 分钟内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **深度思考**：`thinking=True`，用上了才加 $0.0191。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看品牌有没有被提到
- 看引用来源

## 同一家的其他入口

- [豆包网页（未登录）](doubao.web_signed_out.md)：网页，每条 $0.00625。
- [抖音 AI 搜](douyin.ai_search.md)：网页，每条 $0.0253。
- [豆包 App](doubao.app.md)：手机 App，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
