# 知乎直答回答采集接口（`zhihu.zhida`）

用 AskCrawl 在知乎直答里提问：返回回答原文（JSON）。可区分引用和仅列出，要取检索词请[换入口](../reference/README.md#来源和检索词)，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.00765`（约 ¥0.051），每千条 `$7.65`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "zhihu.zhida")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，17 条来源只列 2 条：

```json
{
  "engine": "zhihu.zhida",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "小户型选扫地机器人，核心痛点是**机身和基站占地、家具缝隙钻不进**，所以首选<mark>科沃斯mini</mark>——机身小巧灵活，同时保留了自动集尘、洗拖布、热风烘干的全能基站功能，是目前小户型场景适配度最高的选择之一。\n\n## 为什么小户型要“先看体积，再看功能”\n\n很多小户型用户踩坑的逻辑是反的：先被旗舰机型…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.zhihu.com/answer/2091942614190776901",
      "title": "小户型的扫地机器人该怎么选？",
      "site_name": "知乎",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://www.zhihu.com/answer/2102009764372821419",
      "title": "小户型的扫地机器人该怎么选？",
      "site_name": "知乎",
      "cited": false
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.00765`（约 ¥0.051）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 26 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 10 秒内，九成在 13 秒内（2026-12-22 测 5 条）。

## 适合做什么

- 看被引用的原文
- 收集推荐追问

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/zhihu-zhida/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-zhihu.zhida) · 2026-12-28 · [English](../../en/platforms/zhihu.zhida.md)
