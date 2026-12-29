# 蚂蚁阿福网页回答采集接口（`afu.web`）

用 AskCrawl 在蚂蚁阿福网页里提问：返回回答原文（JSON）。可区分引用和仅列出，可取检索词，截图可选。基础版每条 `$0.0221`（约 ¥0.148），每千条 `$22.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "afu.web")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。2026-11-29 采的真实回答，正文截短，33 条来源只列 2 条：

```json
{
  "engine": "afu.web",
  "prompt": "扁平足适合穿什么跑步鞋？",
  "status": "answered",
  "text": "**结论先行**：扁平足并不等于“必须穿最强支撑的跑鞋”。选鞋的核心是**是否有症状、是否存在过度内旋相关不适或损伤史**，以及**穿着舒适度**。对多数有症状或存在明显过度内旋表现的跑者，优先考虑**稳定型或支撑型跑鞋**，必要时配合**带足弓支撑与内侧楔形结构的鞋垫**；若无症状，则以**舒适、合脚、轻量**为优先…",
  "citations": [
    {
      "position": 1,
      "url": "https://pubmed.ncbi.nlm.nih.gov/35660425/",
      "title": "The effects of foot orthosis and low-dye tape on lower limb joint angles and moments during running in individuals with pes planus",
      "site_name": "PubMed",
      "cited": false
    },
    {
      "position": 2,
      "url": "https://mdn.alipayobjects.com/medlib_data/afts/file/-7ULT4PbfdkAAAAAgCAAAAgAnJhPAQFr",
      "title": "Change of In-Shoe Plantar Pressure According to Types of Shoes (Flat Shoes, Running Shoes, and High Heels)",
      "site_name": "阿里云CDN",
      "cited": false
    }
  ],
  "search_queries": [
    "扁平足跑步鞋推荐 flat feet running shoes 2026",
    "扁平足跑鞋选择指南 overpronation running shoes选购",
    "扁平足运动鞋支撑型跑鞋 stability running shoes"
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 来源和引用标记 | 按网址对照原文 |
| `search_queries` | AI 回答前实际搜索的词 | 直接变成选题和关键词 |

逐条看 `cited`。只有 `true` 算明确引用，`false` 表示仅列出，`null` 或缺失表示未知。

## 价格和时间

- 基础版每条 `$0.0221`（约 ¥0.148）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 9 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在约 2 分钟内，九成在约 3 分钟内。

## 能选什么

- **地区**：basic 选省 `region="广东"`。按 `conditions.actual` 核对，未知留空。
- **深度思考**：`thinking=True`，用上了才加 `$0.0191`。超过试用单条上限，需先充值。
- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0412`。超过试用单条上限，需先充值。

## 适合做什么

- 医疗健康类问题

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/afu-web/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-afu.web) · 2026-12-28 · [English](../../en/platforms/afu.web.md)
