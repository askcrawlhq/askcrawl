# 小红书点点回答采集接口（`xiaohongshu.diandian`）

用 AskCrawl 在小红书点点里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，要取检索词请[换入口](../reference/README.md#来源和检索词)，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.1057`（约 ¥0.708），每千条 `$105.70`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "xiaohongshu.diandian")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。真实回答，正文截短，30 条来源只列 2 条：

```json
{
  "engine": "xiaohongshu.diandian",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒霜，关键是***成分温和、肤感舒适***。可以从防晒类型、成分和自身肤质几个方面来挑选。\n\n#### ✨ 先看懂怎么选\n\n-   **防晒类型：纯物理或物化结合**\n\n    纯物理防晒主要靠氧化锌、二氧化钛等成分在皮肤表面反射紫外线，不被皮肤吸收，刺激性更小，适合重度敏感肌或医美术后恢复期。 物化结合的防…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.xiaohongshu.com/explore/6a4f0a7f00000000150276df",
      "title": "薇诺娜清透防晒乳 （空瓶）",
      "site_name": "小红书",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.xiaohongshu.com/explore/6a8431d6000000000502a51c",
      "site_name": "小红书",
      "cited": null
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 基础版列出的来源 | 按网址对照原文 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.1057`（约 ¥0.708）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。基础版已超出单条上限，采自己的题需先充值。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 22 秒内，九成在 32 秒内。

## 能选什么

- 平台分享链接随回答提供，读 `evidence.share_url`。

## 同一家的其他入口

- [小红书点点（网页）](xiaohongshu.diandian_web.md)：网页，每条 `$0.2113`。
- [小红书点点（App）](xiaohongshu.diandian_app.md)：手机 App，每条 `$0.2113`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/xiaohongshu-diandian/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-xiaohongshu.diandian) · 2026-12-28 · [English](../../en/platforms/xiaohongshu.diandian.md)
