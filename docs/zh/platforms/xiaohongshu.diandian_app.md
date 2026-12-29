# 小红书点点（App）回答采集接口（`xiaohongshu.diandian_app`）

用 AskCrawl 在小红书点点（App）里提问：返回回答原文（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.2113`（约 ¥1.4），每千条 `$211.30`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "xiaohongshu.diandian_app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，16 条来源只列 2 条：

```json
{
  "engine": "xiaohongshu.diandian_app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "敏感肌选防晒，核心就一个原则：​***​先看成分温和度，再看肤感，最后才看防晒力​***​。以下按\"被多人验证不过敏 + 日常好用\"两个维度筛选，给你按场景分好。\n\n#### ☁️ 日常通勤首选\n\n​**​<u>薇诺娜清透防晒乳</u>​**​——国内敏感肌圈公认的\"安全牌\"。纯化学防晒但用的都是大分子、低渗透的防晒剂…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.xiaohongshu.com/explore/6a2e880300000000080275c8",
      "title": "防晒篇｜敏感肌的防晒日常",
      "site_name": "小红书",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://www.xiaohongshu.com/explore/6ad032c6000000000a01f281",
      "title": "4只自用高频防晒霜｜只写真实感受✨",
      "site_name": "小红书",
      "cited": false
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.2113`（约 ¥1.4）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。基础版已超出单条上限，采自己的题需先充值。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在约 4 分钟内，九成在约 5 分钟内。

## 能选什么

- **截图**：基础版，用 `screenshot=True` 请求截图。截到才另收 `$0.0191`。仅加图时每条最高 `$0.2304`。超过试用单条上限，需先充值。

## 适合做什么

- 看 App 和接口结果的差别

## 同一家的其他入口

- [小红书点点](xiaohongshu.diandian.md)：平台内，每条 `$0.1057`。
- [小红书点点（网页）](xiaohongshu.diandian_web.md)：网页，每条 `$0.2113`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/xiaohongshu-diandian-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-xiaohongshu.diandian_app) · 2026-12-28 · [English](../../en/platforms/xiaohongshu.diandian_app.md)
