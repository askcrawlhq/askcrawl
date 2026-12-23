# 千问网页回答采集接口（`qwen.web`）

用 AskCrawl 在千问网页里提问：给它问题，返回回答原文、引用来源、AI 搜过的词（JSON）。每条 $0.00625（约 ¥0.042），每千条 $6.25，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "qwen.web", max_price="0.02", idempotency_key="qwen-web-1")
answer = next(a for a in run if a["engine"] == "qwen.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "qwen.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "为小户型挑选扫地机器人，核心逻辑与常规家庭有所不同。与其追求顶配参数，不如将预算精准投入到解决小户型特有痛点上，例如机身厚度、贴边清洁和基站体积。\n\n🎯 小户型选购三大核心\n\n1.  机身要薄，钻缝要快\n    小户型家具通常比较紧凑，床底、沙发底是积灰重灾区。优先选择机身高度在 9.5厘米以下 的机型，确保能轻松进入…",
  "citations": [
    {
      "url": "https://www.douyin.com/video/7660393152062923963",
      "title": "入手扫地机踩坑频发，根源多是选型失当。租房小户型、养宠、大户型需求差异极大，挑选逻辑各不相同。2000-4000元档位机型侧重不同，理清选购要点再下手，追觅、科沃斯、石头热门款适配场景一目了然。",
      "site_name": "小7研究员"
    },
    {
      "url": "https://page.sm.cn/blm/video-page-710/video?h=www.bilibili.com&id=26_5b6bf96cbc2933f376bf2b34be9c8ff3",
      "title": "【长发养宠家庭怎么挑扫地机？】2026年10月27款扫地机器人分层推荐｜1000到7000元全价位机型梳理",
      "site_name": "哔哩哔哩"
    }
  ],
  "search_queries": [
    "小户型扫地机器人选购指南",
    "2026年高性价比扫地机器人推荐"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

## 价格和时间

- 基础版每条 $0.00625（约 ¥0.042）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 32 条。
- 多久出结果：一半在 38 秒内，九成在约 2 分钟内。

## 适合做什么

- 看 AI 搜了哪些词
- 看视频

## 同一家的其他入口

- [千问网页（可截图）](qwen.web_screenshot.md)：网页，每条 $0.0191。
- [夸克搜索](quark.search.md)：网页，每条 $0.0191。
- [夸克对话网页](quark.chat.md)：网页，每条 $0.0191。
- [千问 App](qwen.app.md)：手机 App，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
