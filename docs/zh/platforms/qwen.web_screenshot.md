# 千问网页（可截图）回答采集接口（`qwen.web_screenshot`）

用 AskCrawl 在千问网页（可截图）里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("预算 2000 元左右的扫地机器人买哪款？", "qwen.web_screenshot", max_price="0.04", idempotency_key="qwen-web-screenshot-1")
answer = next(a for a in run if a["engine"] == "qwen.web_screenshot")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-12-22 采的真实回答，正文截短，7 条来源只列 2 条：

```json
{
  "engine": "qwen.web_screenshot",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "在2000元左右的预算范围内，扫地机器人市场已经能够提供非常实用且功能相对全面的入门级产品。这个价位的机器通常具备基础的扫拖一体、激光导航和自动回充功能，非常适合中小户型或追求高性价比的家庭。\n\n结合最新的市场信息和评测数据，我为你整理了以下几款在2000元价位段值得考虑的机型，并分析了它们的优缺点，帮助你做出选择。\n…",
  "citations": [
    {
      "url": "https://elec.it168.com/a2026/1217/6965/000006965519.shtml",
      "title": "2026年扫地机器人怎么选:1799元米家5C对决3645元石头P20 Max,差的钱花在哪",
      "site_name": "IT168家电厨卫频道",
      "cited": true
    },
    {
      "url": "https://news.pconline.com.cn/2130/21302952.html",
      "title": "?2026年扫地机器人排名与推荐：哪款口碑最好 全价位选购指南",
      "site_name": "太平洋科技",
      "cited": true
    }
  ],
  "search_queries": [
    "2026年2000元左右扫地机器人推荐",
    "2026年2000元预算扫地机器人怎么选",
    "2026年2000元左右扫地机器人性价比排行"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在 84 秒内，九成在约 2 分钟内（2026-12-22 测 40 条）。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **深度思考**：`thinking=True`，用上了才加 $0.0191。
- **截图**：`screenshot=True`，截到才收费。同时给平台官方的分享链接，点开就是那次对话。

## 适合做什么

- 要截图、选省或深度思考时用

## 同一家的其他入口

- [千问网页](qwen.web.md)：网页，每条 $0.00625。
- [夸克搜索](quark.search.md)：网页，每条 $0.0191。
- [夸克对话网页](quark.chat.md)：网页，每条 $0.0191。
- [千问 App](qwen.app.md)：手机 App，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
