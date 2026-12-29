# 千问网页（可截图）回答采集接口（`qwen.web_screenshot`）

用 AskCrawl 在千问网页（可截图）里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "qwen.web_screenshot")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-12-22 采的真实回答，正文截短，7 条来源只列 2 条：

```json
{
  "engine": "qwen.web_screenshot",
  "prompt": "预算 2000 元左右的扫地机器人买哪款？",
  "status": "answered",
  "text": "在2000元左右的预算范围内，扫地机器人市场已经能够提供非常实用且功能相对全面的入门级产品。这个价位的机器通常具备基础的扫拖一体、激光导航和自动回充功能，非常适合中小户型或追求高性价比的家庭。\n\n结合最新的市场信息和评测数据，我为你整理了以下几款在2000元价位段值得考虑的机型，并分析了它们的优缺点，帮助你做出选择。\n…",
  "citations": [
    {
      "position": 1,
      "url": "https://elec.it168.com/a2026/1217/6965/000006965519.shtml",
      "title": "2026年扫地机器人怎么选:1799元米家5C对决3645元石头P20 Max,差的钱花在哪",
      "site_name": "IT168家电厨卫频道",
      "cited": true
    },
    {
      "position": 2,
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
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 84 秒内，九成在约 2 分钟内（2026-12-22 测 40 条）。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。

## 适合做什么

- 要截图、选省或深度思考时用

## 同一家的其他入口

- [千问网页](qwen.web.md)：网页，每条 `$0.00625`。
- [夸克搜索](quark.search.md)：网页，每条 `$0.0191`。
- [夸克对话网页](quark.chat.md)：网页，每条 `$0.0191`。
- [千问 App](qwen.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/qwen-answers.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/qwen-web-screenshot/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-qwen.web_screenshot) · 2026-12-28 · [English](../../en/platforms/qwen.web_screenshot.md)
