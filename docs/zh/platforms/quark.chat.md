# 夸克对话网页回答采集接口（`quark.chat`）

用 AskCrawl 在夸克对话网页里提问：返回回答原文（JSON）。仅列出来源，是否引用未知，可取检索词，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "quark.chat")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，8 条来源只列 2 条：

```json
{
  "engine": "quark.chat",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "对于扁平足跑者来说，选对跑鞋的核心在于**“稳定支撑”**，而不是盲目追求“软弹”。扁平足在跑步落地时容易出现**过度内旋（足外翻）**，如果鞋子支撑不足，足弓会过度塌陷，长期下来容易引发足底筋膜炎、膝盖内侧疼痛甚至胫骨应力综合征。\n\n结合2026年最新的跑鞋科技和市场反馈，我为你整理了以下选购指南和具体鞋款推荐：\n\n…",
  "citations": [
    {
      "position": 1,
      "url": "https://health.people.com.cn/n1/2025/0327/c14739-40447808.html",
      "title": "跑步不将就 装备有讲究--健康·生活--人民网",
      "site_name": "人民网",
      "cited": null
    },
    {
      "position": 2,
      "url": "https://www.toutiao.com/a7633334678988833320/",
      "title": "2026年慢跑鞋终极选购指南：这10双闭眼入不踩雷（附避雷攻略） - 今日头条",
      "site_name": "今日头条",
      "cited": null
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
| `citations` | 基础版列出的来源 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `videos` | 回答里的视频、作者和时长 | 找该合作的视频和作者 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 77 秒内，九成在 96 秒内。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 看视频

## 同一家的其他入口

- [千问网页](qwen.web.md)：网页，每条 `$0.00625`。
- [千问网页（可截图）](qwen.web_screenshot.md)：网页，每条 `$0.0191`。
- [夸克搜索](quark.search.md)：网页，每条 `$0.0191`。
- [千问 App](qwen.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/quark-ai-search.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/quark-chat/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-quark.chat) · 2026-12-28 · [English](../../en/platforms/quark.chat.md)
