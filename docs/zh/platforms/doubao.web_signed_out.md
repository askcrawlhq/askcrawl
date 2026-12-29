# 豆包网页（未登录）回答采集接口（`doubao.web_signed_out`）

用 AskCrawl 在豆包网页（未登录）里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.00625`（约 ¥0.042），每千条 `$6.25`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "doubao.web_signed_out")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。真实回答，正文截短，22 条来源只列 2 条：

```json
{
  "engine": "doubao.web_signed_out",
  "prompt": "中小企业用什么CRM系统好？",
  "status": "answered",
  "text": "一句话结论：没有最好，优先按场景匹配；绝大多数中小企业优先选国内 SaaS，轻量小团队可以先用免费/低价版跑流程，B2B、私域、工贸、外贸再定向挑。\n\n国内主流\n1. 销帮帮 / EC（企微 SCRM 方向）\n   适合靠企业微信获客、私域转化、外勤销售；跟进提醒、客户防撞单、聊天关联客户记录做得贴近国内销售习惯，上手…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.iesdouyin.com/share/video/7699331560521385573",
      "title": "2026国内外CRM热门盘点：8款主流CRM系统怎么选？ 本期整理简道云CRM管理系统、销售易、纷享销客、神州云动CloudCC、Salesforce、Microsoft Dynamics 365",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.iesdouyin.com/share/video/7626678453391166747",
      "title": "2026年适合小微企业的客户管理软件排名 #客户管理软件 #客户管理系统 #crm软件 #crm系统 #客户管理",
      "cited": null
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
| `citations` | 基础版列出的来源 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.00625`（约 ¥0.042）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 32 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 28 秒内，九成在 60 秒内。

## 适合做什么

- 看品牌有没有被提到
- 看 AI 搜了哪些词

## 同一家的其他入口

- [豆包网页](doubao.web.md)：网页，每条 `$0.0191`。
- [抖音 AI 搜](douyin.ai_search.md)：网页，每条 `$0.0253`。
- [豆包 App](doubao.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/doubao-web-batch.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/doubao-web-signed-out/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-doubao.web_signed_out) · 2026-12-28 · [English](../../en/platforms/doubao.web_signed_out.md)
