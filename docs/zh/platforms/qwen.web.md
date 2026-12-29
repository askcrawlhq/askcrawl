# 千问网页回答采集接口（`qwen.web`）

用 AskCrawl 在千问网页里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.00625`（约 ¥0.042），每千条 `$6.25`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "qwen.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，10 条来源只列 2 条：

```json
{
  "engine": "qwen.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "为小户型挑选扫地机器人，核心逻辑与常规家庭有所不同。与其追求顶配参数，不如将预算精准投入到解决小户型特有痛点上，例如机身厚度、贴边清洁和基站体积。\n\n🎯 小户型选购三大核心\n\n1.  机身要薄，钻缝要快\n    小户型家具通常比较紧凑，床底、沙发底是积灰重灾区。优先选择机身高度在 9.5厘米以下 的机型，确保能轻松进入…",
  "citations": [
    {
      "position": 1,
      "title": "入手扫地机踩坑频发，根源多是选型失当。租房小户型、养宠、大户型需求差异极大，挑选逻辑各不相同。2000-4000元档位机型侧重不同，理清选购要点再下手，追觅、科沃斯、石头热门款适配场景一目了然。",
      "site_name": "小7研究员",
      "cited": null
    },
    {
      "position": 2,
      "title": "【长发养宠家庭怎么挑扫地机？】2026年10月27款扫地机器人分层推荐｜1000到7000元全价位机型梳理",
      "site_name": "哔哩哔哩",
      "cited": null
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
| `citations` | 基础版列出的来源 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.00625`（约 ¥0.042）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 32 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 38 秒内，九成在约 2 分钟内。

## 能选什么

- 问题最多 1,000 字符。带完整网址改用 `qwen.web_screenshot`。

## 适合做什么

- 看 AI 搜了哪些词
- 看视频

## 同一家的其他入口

- [千问网页（可截图）](qwen.web_screenshot.md)：网页，每条 `$0.0191`。
- [夸克搜索](quark.search.md)：网页，每条 `$0.0191`。
- [夸克对话网页](quark.chat.md)：网页，每条 `$0.0191`。
- [千问 App](qwen.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/qwen-answers.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/qwen-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-qwen.web) · 2026-12-28 · [English](../../en/platforms/qwen.web.md)
