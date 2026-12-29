# 夸克搜索回答采集接口（`quark.search`）

用 AskCrawl 在夸克搜索里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，截图可选。基础版每条 `$0.0191`（约 ¥0.128），每千条 `$19.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "quark.search")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，17 条来源只列 2 条：

```json
{
  "engine": "quark.search",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "扁平足跑步时，足部容易过度向内翻转（过度内旋），因此适合选择**以支撑和稳定为核心**的跑鞋，而非一味追求柔软缓震的鞋款。\n\n以下是为扁平足选择跑步鞋的具体建议和推荐方向：\n\n### 核心选购要点\n\n*   **强支撑与稳定性**：这是首要考虑因素。应选择足弓内侧有承托设计、中底采用双密度材料（内侧更硬）或带有导轨、T…",
  "citations": [
    {
      "position": 1,
      "title": "扁平足穿运动跑鞋哪个牌子好-聚超值",
      "site_name": "太平洋聚超值",
      "cited": false
    },
    {
      "position": 2,
      "title": "扁平足跑鞋国货选品指南-百度",
      "site_name": "百度移动端",
      "cited": false
    }
  ],
  "search_queries": [
    "扁平足适合穿的跑步鞋",
    "扁平足跑步鞋推荐"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0191`（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 10 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 81 秒内，九成在约 3 分钟内。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **截图**：基础版，用 `screenshot=True` 请求截图。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0382`。超过试用单条上限，需先充值。
- 只截网页回答部分。

## 适合做什么

- 看引用来源

## 同一家的其他入口

- [千问网页](qwen.web.md)：网页，每条 `$0.00625`。
- [千问网页（可截图）](qwen.web_screenshot.md)：网页，每条 `$0.0191`。
- [夸克对话网页](quark.chat.md)：网页，每条 `$0.0191`。
- [千问 App](qwen.app.md)：手机 App，每条 `$0.0191`。

不同入口分开采、分开算。

[查看同平台的操作和输出](../answers/quark-ai-search.md)

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/quark-search/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-quark.search) · 2026-12-28 · [English](../../en/platforms/quark.search.md)
