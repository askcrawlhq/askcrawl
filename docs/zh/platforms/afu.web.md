# 蚂蚁阿福网页回答采集接口（`afu.web`）

用 AskCrawl 在蚂蚁阿福网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0221（约 ¥0.148），每千条 $22.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("扁平足适合穿什么跑步鞋？", "afu.web", max_price="0.05", idempotency_key="afu-web-1")
answer = next(a for a in run if a["engine"] == "afu.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，33 条来源只列 2 条：

```json
{
  "engine": "afu.web",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "**结论先行**：扁平足并不等于“必须穿最强支撑的跑鞋”。选鞋的核心是**是否有症状、是否存在过度内旋相关不适或损伤史**，以及**穿着舒适度**。对多数有症状或存在明显过度内旋表现的跑者，优先考虑**稳定型或支撑型跑鞋**，必要时配合**带足弓支撑与内侧楔形结构的鞋垫**；若无症状，则以**舒适、合脚、轻量**为优先…",
  "citations": [
    {
      "url": "https://mdn.alipayobjects.com/medlib_data/afts/file/ucmPSKqgufQAAAAAgCAAAAgAnJhPAQFr",
      "title": "Design feature combinations effects of running shoe on plantar pressure during heel landing: A finite element analysis with Taguchi optimization approach",
      "site_name": "阿里云CDN",
      "cited": true
    },
    {
      "url": "https://www.clinicalkey.com/#!/content/journal/1-s2.0-S0966636225002334",
      "title": "Effects of foot orthoses on lower extremity joint kinematics and kinetics in runners with asymptomatic flatfeet: A systematic review and meta-analysis",
      "site_name": "ClinicalKey",
      "cited": true
    }
  ],
  "search_queries": [
    "扁平足跑步鞋推荐 flat feet running shoes 2026",
    "扁平足跑鞋选择指南 overpronation running shoes选购",
    "扁平足运动鞋支撑型跑鞋 stability running shoes"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

## 价格和时间

- 基础版每条 $0.0221（约 ¥0.148）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 9 条。
- 多久出结果：一半在约 2 分钟内，九成在约 3 分钟内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **深度思考**：`thinking=True`，用上了才加 $0.0191。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 医疗健康类问题

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
