# 豆包网页（未登录）回答采集接口（`doubao.web_signed_out`）

用 AskCrawl 在豆包网页（未登录）里提问：给它问题，返回回答原文、引用来源、AI 搜过的词（JSON）。每条 $0.00625（约 ¥0.042），每千条 $6.25，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("中小企业用什么CRM系统好？", "doubao.web_signed_out", max_price="0.02", idempotency_key="doubao-web-signed-out-1")
answer = next(a for a in run if a["engine"] == "doubao.web_signed_out")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

真实回答，正文截短，22 条来源只列 2 条：

```json
{
  "engine": "doubao.web_signed_out",
  "prompt": "中小企业用什么CRM系统好？",
  "status": "answered",
  "text": "一句话结论：没有最好，优先按场景匹配；绝大多数中小企业优先选国内 SaaS，轻量小团队可以先用免费/低价版跑流程，B2B、私域、工贸、外贸再定向挑。\n\n国内主流\n1. 销帮帮 / EC（企微 SCRM 方向）\n   适合靠企业微信获客、私域转化、外勤销售；跟进提醒、客户防撞单、聊天关联客户记录做得贴近国内销售习惯，上手…",
  "citations": [
    {
      "url": "https://www.iesdouyin.com/share/video/7699331560521385573",
      "title": "2026国内外CRM热门盘点：8款主流CRM系统怎么选？ 本期整理简道云CRM管理系统、销售易、纷享销客、神州云动CloudCC、Salesforce、Microsoft Dynamics 365"
    },
    {
      "url": "https://www.iesdouyin.com/share/video/7626678453391166747",
      "title": "2026年适合小微企业的客户管理软件排名 #客户管理软件 #客户管理系统 #crm软件 #crm系统 #客户管理"
    }
  ],
  "search_queries": [
    "中小企业CRM推荐 2026",
    "适合小微企业CRM对比 价格 功能 优缺点",
    "中小企业CRM系统怎么选"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

## 价格和时间

- 基础版每条 $0.00625（约 ¥0.042）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 32 条。
- 多久出结果：一半在 28 秒内，九成在 60 秒内。

## 适合做什么

- 看品牌有没有被提到
- 看 AI 搜了哪些词

## 同一家的其他入口

- [豆包网页](doubao.web.md)：网页，每条 $0.0191。
- [抖音 AI 搜](douyin.ai_search.md)：网页，每条 $0.0253。
- [豆包 App](doubao.app.md)：手机 App，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
