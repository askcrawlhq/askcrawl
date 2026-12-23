# 小红书点点回答采集接口（`xiaohongshu.diandian`）

用 AskCrawl 在小红书点点里提问：给它问题，返回回答原文、引用来源（JSON）。每条 $0.1057（约 ¥0.708），每千条 $105.70，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("敏感肌用什么防晒霜比较好？", "xiaohongshu.diandian", max_price="0.22", idempotency_key="xiaohongshu-diandian-1")
answer = next(a for a in run if a["engine"] == "xiaohongshu.diandian")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

真实回答，正文截短，30 条来源只列 2 条：

```json
{
  "engine": "xiaohongshu.diandian",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒霜，关键是***成分温和、肤感舒适***。可以从防晒类型、成分和自身肤质几个方面来挑选。\n\n#### ✨ 先看懂怎么选\n\n-   **防晒类型：纯物理或物化结合**\n\n    纯物理防晒主要靠氧化锌、二氧化钛等成分在皮肤表面反射紫外线，不被皮肤吸收，刺激性更小，适合重度敏感肌或医美术后恢复期。 物化结合的防…",
  "citations": [
    {
      "url": "https://www.xiaohongshu.com/explore/6a4f0a7f00000000150276df",
      "title": "薇诺娜清透防晒乳 （空瓶）",
      "site_name": "小红书"
    },
    {
      "url": "https://www.xiaohongshu.com/explore/6a8431d6000000000502a51c",
      "site_name": "小红书"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |

## 价格和时间

- 基础版每条 $0.1057（约 ¥0.708）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 多久出结果：一半在 22 秒内，九成在 32 秒内。

## 适合做什么

- 看回答用了哪些笔记

## 同一家的其他入口

- [小红书点点（网页）](xiaohongshu.diandian_web.md)：网页，每条 $0.2113。
- [小红书点点（App）](xiaohongshu.diandian_app.md)：手机 App，每条 $0.2113。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
