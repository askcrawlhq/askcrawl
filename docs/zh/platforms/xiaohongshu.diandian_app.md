# 小红书点点（App）回答采集接口（`xiaohongshu.diandian_app`）

用 AskCrawl 在小红书点点（App）里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）（JSON）。每条 $0.2113（约 ¥1.4），每千条 $211.30，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("敏感肌用什么防晒霜比较好？", "xiaohongshu.diandian_app", max_price="0.43", idempotency_key="xiaohongshu-diandian-app-1")
answer = next(a for a in run if a["engine"] == "xiaohongshu.diandian_app")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，16 条来源只列 2 条：

```json
{
  "engine": "xiaohongshu.diandian_app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒，核心就一个原则：​***​先看成分温和度，再看肤感，最后才看防晒力​***​。以下按\"被多人验证不过敏 + 日常好用\"两个维度筛选，给你按场景分好。\n\n#### ☁️ 日常通勤首选\n\n​**​<u>薇诺娜清透防晒乳</u>​**​——国内敏感肌圈公认的\"安全牌\"。纯化学防晒但用的都是大分子、低渗透的防晒剂…",
  "citations": [
    {
      "url": "https://www.xiaohongshu.com/explore/69b77d810000000023005770",
      "title": "薇诺娜清透防晒乳",
      "site_name": "小红书",
      "cited": true
    },
    {
      "url": "https://www.xiaohongshu.com/explore/69e1f4b3000000001d01873b",
      "title": "薇诺娜防晒成分解析:这防晒真的温和吗？",
      "site_name": "小红书",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |

## 价格和时间

- 基础版每条 $0.2113（约 ¥1.4）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 多久出结果：一半在约 4 分钟内，九成在约 5 分钟内。

## 能选什么

- **截图**：`screenshot=True`，截到才收费。

## 适合做什么

- 看 App 和接口结果的差别

## 同一家的其他入口

- [小红书点点](xiaohongshu.diandian.md)：平台内，每条 $0.1057。
- [小红书点点（网页）](xiaohongshu.diandian_web.md)：网页，每条 $0.2113。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
