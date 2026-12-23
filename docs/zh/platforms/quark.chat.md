# 夸克对话网页回答采集接口（`quark.chat`）

用 AskCrawl 在夸克对话网页里提问：给它问题，返回回答原文、引用来源、AI 搜过的词（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("扁平足适合穿什么跑步鞋？", "quark.chat", max_price="0.04", idempotency_key="quark-chat-1")
answer = next(a for a in run if a["engine"] == "quark.chat")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，8 条来源只列 2 条：

```json
{
  "engine": "quark.chat",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "对于扁平足跑者来说，选对跑鞋的核心在于**“稳定支撑”**，而不是盲目追求“软弹”。扁平足在跑步落地时容易出现**过度内旋（足外翻）**，如果鞋子支撑不足，足弓会过度塌陷，长期下来容易引发足底筋膜炎、膝盖内侧疼痛甚至胫骨应力综合征。\n\n结合2026年最新的跑鞋科技和市场反馈，我为你整理了以下选购指南和具体鞋款推荐：\n\n…",
  "citations": [
    {
      "url": "https://health.people.com.cn/n1/2025/0327/c14739-40447808.html",
      "title": "跑步不将就 装备有讲究--健康·生活--人民网",
      "site_name": "人民网"
    },
    {
      "url": "https://www.toutiao.com/a7633334678988833320/",
      "title": "2026年慢跑鞋终极选购指南：这10双闭眼入不踩雷（附避雷攻略） - 今日头条",
      "site_name": "今日头条"
    }
  ],
  "search_queries": [
    "扁平足跑步鞋选购指南 支撑稳定",
    "扁平足跑步鞋品牌推荐"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在 77 秒内，九成在 96 秒内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 看视频

## 同一家的其他入口

- [千问网页](qwen.web.md)：网页，每条 $0.00625。
- [千问网页（可截图）](qwen.web_screenshot.md)：网页，每条 $0.0191。
- [夸克搜索](quark.search.md)：网页，每条 $0.0191。
- [千问 App](qwen.app.md)：手机 App，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
