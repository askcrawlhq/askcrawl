# 智谱网页回答采集接口（`zhipu.web`）

用 AskCrawl 在智谱网页里提问：给它问题，返回回答原文、引用来源（标出哪些用进了回答）、AI 搜过的词（JSON）。每条 $0.0634（约 ¥0.425），每千条 $63.40，没有月费，没采到不收费。

## 跑一次

```bash
pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 演示 Key，不用注册，返回下面这条。换成自己的 Key 就是现场采集
run = client.ask_many("适合小户型的扫地机器人推荐哪款？", "zhipu.web", max_price="0.13", idempotency_key="zhipu-web-1")
answer = next(a for a in run if a["engine"] == "zhipu.web")
print(answer["text"])
print([c["url"] for c in answer["citations"] or []])
```

## 返回什么

2026-11-29 采的真实回答，正文截短，15 条来源只列 2 条：

```json
{
  "engine": "zhipu.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "为小户型挑选扫地机器人，核心在于**“钻得进去、放得下、避得开”**，而不是盲目追求参数堆砌。下面我结合你的需求，梳理了关键选购要点和具体机型推荐。\n\n### 🧠 先搞懂小户型的三大核心痛点\n小户型空间紧张，选购逻辑和大户型完全不同。你需要优先考虑以下三点：\n\n1.  **机身高度是“生死线”**：这决定了机器人能否钻…",
  "citations": [
    {
      "url": "https://www.sina.cn/gc/article/nixxqms4474780.html",
      "title": "扫地机器人什么牌子最好最实用?四大品牌6大系列实测2026补贴攻略FAQ",
      "site_name": "sina",
      "cited": true
    },
    {
      "url": "https://www.sina.cn/gc/article/niyyeut2174614.html",
      "title": "科沃斯X系列扫地机小户型和石头比哪个更值?3个维度实测FAQ",
      "site_name": "sina",
      "cited": true
    }
  ],
  "search_queries": [
    "\"小户型\" 扫地机器人 推荐 2025 2026",
    "超薄 扫地机器人 家具底部",
    "扫地机器人 评测 \"小户型\""
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 回答用到的网页，尽量标出进正文还是只搜到 | 找出 AI 信任的网站和页面 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `search_steps` | 每次搜了什么词、搜回了哪些网页 | 比较"搜到了"和"引用了"差在哪 |
| `reasoning` | 平台展示出来的思考过程 | 了解 AI 怎么比较品牌 |

## 价格和时间

- 基础版每条 $0.0634（约 ¥0.425）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 多久出结果：一半在 79 秒内，九成在 95 秒内。

## 能选什么

- **深度思考**：`thinking=True`，不加价。

## 适合做什么

- 看每次检索搜回了哪些网页

[全部入口](README.md) · [按问题找做法](../answers/README.md) · [文档](https://www.askcrawl.com/zh/docs/) · [建 Key](https://www.askcrawl.com/zh/console/keys/?utm_source=github-docs)
