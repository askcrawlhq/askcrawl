# 智谱网页回答采集接口（`zhipu.web`）

用 AskCrawl 在智谱网页里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，要留图请[选可截图的入口](../reference/README.md#截图和平台分享)。基础版每条 `$0.0634`（约 ¥0.425），每千条 `$63.40`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "zhipu.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，15 条来源只列 2 条：

```json
{
  "engine": "zhipu.web",
  "prompt": "适合小户型的扫地机器人推荐哪款？",
  "status": "answered",
  "text": "为小户型挑选扫地机器人，核心在于**“钻得进去、放得下、避得开”**，而不是盲目追求参数堆砌。下面我结合你的需求，梳理了关键选购要点和具体机型推荐。\n\n### 🧠 先搞懂小户型的三大核心痛点\n小户型空间紧张，选购逻辑和大户型完全不同。你需要优先考虑以下三点：\n\n1.  **机身高度是“生死线”**：这决定了机器人能否钻…",
  "citations": [
    {
      "position": 1,
      "url": "https://www.sina.cn/gc/article/nixxqms4474780.html",
      "title": "扫地机器人什么牌子最好最实用?四大品牌6大系列实测2026补贴攻略FAQ",
      "site_name": "sina",
      "cited": true
    },
    {
      "position": 2,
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
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |
| `search_steps` | 每次搜了什么词、搜回了哪些网页 | 比较"搜到了"和"引用了"差在哪 |
| `reasoning` | 平台展示出来的思考过程 | 了解 AI 怎么比较品牌 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0634`（约 ¥0.425）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。基础版已超出单条上限，采自己的题需先充值。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 79 秒内，九成在 95 秒内。

## 能选什么

- 平台分享链接随回答提供，读 `evidence.share_url`。
- **深度思考**：`thinking=True`，不加价。

## 适合做什么

- 看每次检索搜回了哪些网页

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/zhipu-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-zhipu.web) · 2026-12-28 · [English](../../en/platforms/zhipu.web.md)
