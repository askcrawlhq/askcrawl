# 知乎直答回答采集接口（`zhihu.zhida`）

用 AskCrawl 在知乎直答里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.00765（约 ¥0.051），每千条 $7.65，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "zhihu.zhida", max_price="0.02", idempotency_key="zhihu-zhida-1")
answer = next(a for a in run if a["engine"] == "zhihu.zhida")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，17 条来源只列 2 条：

```json
{
  "engine": "zhihu.zhida",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "小户型选扫地机器人，核心痛点是**机身和基站占地、家具缝隙钻不进**，所以首选<mark>科沃斯mini</mark>——机身小巧灵活，同时保留了自动集尘、洗拖布、热风烘干的全能基站功能，是目前小户型场景适配度最高的选择之一。\n\n## 为什么小户型要“先看体积，再看功能”\n\n很多小户型用户踩坑的逻辑是反的：先被旗舰机型…",
  "citations": [
    {
      "url": "https://www.zhihu.com/answer/2026632976755094903",
      "title": "市面上的扫地机器人哪款更适合小户型？",
      "site_name": "知乎",
      "cited": true
    },
    {
      "url": "https://zhuanlan.zhihu.com/p/504267054",
      "title": "2026年扫地机器人推荐，全价位20＋款扫地机器人强强对比！(石头/科沃斯/追觅/云鲸/米家/美的哪个品牌的扫地机器人性价比高？)",
      "site_name": "知乎",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |

## 价格和时间

- 基础版每条 $0.00765（约 ¥0.051）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 26 条。
- 多久出结果：一半在 10 秒内，九成在 13 秒内（2026-12-22 测 5 条）。

## 适合做什么

- 看被引用的原文
- 收集推荐追问

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
