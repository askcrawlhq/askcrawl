# 夸克搜索回答采集接口（`quark.search`）

用 AskCrawl 在夸克搜索里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0191（约 ¥0.128），每千条 $19.10，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("扁平足适合穿什么跑步鞋？", "quark.search", max_price="0.04", idempotency_key="quark-search-1")
answer = next(a for a in run if a["engine"] == "quark.search")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，17 条来源只列 2 条：

```json
{
  "engine": "quark.search",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "<k1>扁平足跑步时，足部容易过度向内翻转（过度内旋），因此适合选择**以支撑和稳定为核心**的跑鞋，而非一味追求柔软缓震的鞋款。</k1>\n\n[(image_text_list_1)]\n\n以下是为扁平足选择跑步鞋的具体建议和推荐方向：\n\n### 核心选购要点\n\n*   **强支撑与稳定性**：这是首要考虑因素。应选择…",
  "citations": [
    {
      "url": "https://jbk.39.net/bpz/230916/i6ff65t.html",
      "title": "扁平足适合穿什么跑鞋？选错鞋可能加重足部不适_扁平足_39疾病百科",
      "site_name": "39健康网",
      "cited": true
    },
    {
      "url": "https://m.39.net/disease/a_a8g00jk.html",
      "title": "扁平足的跑步鞋怎么选？避开这些误区_扁平足_手机39疾病百科网",
      "site_name": "39健康网",
      "cited": true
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
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |

## 价格和时间

- 基础版每条 $0.0191（约 ¥0.128）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 $0.20，约够 10 条。
- 多久出结果：一半在 81 秒内，九成在约 3 分钟内。

## 能选什么

- **地区**：`country` 或省份可选，验证过 31 个。
- **截图**：`screenshot=True`，截到才收费。

## 适合做什么

- 看引用来源

## 同一家的其他入口

- [千问网页](qwen.web.md)：网页，每条 $0.00625。
- [千问网页（可截图）](qwen.web_screenshot.md)：网页，每条 $0.0191。
- [夸克对话网页](quark.chat.md)：网页，每条 $0.0191。
- [千问 App](qwen.app.md)：手机 App，每条 $0.0191。

网页、App 和官方接口给的回答不一样，分开采、分开算。

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
