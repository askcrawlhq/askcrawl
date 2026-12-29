# 百度 AI 搜索回答采集接口（`baidu.ai_search`）

用 AskCrawl 在百度 AI 搜索里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.00625`（约 ¥0.042），每千条 `$6.25`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "baidu.ai_search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，6 条来源只列 2 条：

```json
{
  "engine": "baidu.ai_search",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "小户型选扫地机器人，重点看机身薄、转弯灵活、避障准、基站小，50-80㎡更推荐圆拖布水箱版扫地机，50㎡以下可考虑手持洗地机或无基站超薄款。\n\n怎么挑更适合小户型\n\n- 机身要薄：优先选厚度8cm左右、能钻进沙发底和床底的机型，避免边角扫不到。\n- 转弯要灵活：小户型家具密集，选转弯半径小、能绕桌椅腿穿行的型号，贴边覆…",
  "citations": [
    {
      "position": 1,
      "title": "扫地机器人推荐2026选购必看|科沃斯、石头、小米、追觅扫地机器人哪款好?",
      "site_name": "野树长生",
      "cited": true
    },
    {
      "position": 2,
      "title": "2026扫地机避坑指南:别被参数忽悠,6款闭眼入扫地机器人推荐!不踩坑",
      "site_name": "胖胖的茂哥",
      "cited": true
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |
| `places` | 回答里列出的门店、餐厅、酒店：店名、地址、电话、评分、营业状态和坐标 | 问“附近哪家好”，看自己的店在不在里面、排第几 |
| `ads` | 广告位、广告主、文案和附加链接 | 看谁在 AI 回答旁边投广告 |
| `search_page` | 同一次采集里的自然排名、相关搜索和聚合块 | 同时看 AI 引用和自然排名 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.00625`（约 ¥0.042）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 32 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 15 秒内，九成在 60 秒内。

## 适合做什么

- 同时看 AI 回答、自然排名和广告

## 同一家的其他入口

- [文心网页](ernie.web.md)：网页，每条 `$0.0021`。
- [文心网页（可截图）](ernie.web_screenshot.md)：网页，每条 `$0.0191`。
- [文心 App](ernie.app.md)：手机 App，每条 `$0.0221`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/baidu-ai-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-baidu.ai_search) · 2026-12-28 · [English](../../en/platforms/baidu.ai_search.md)
