# 文心 App 回答采集接口（`ernie.app`）

用 AskCrawl 在文心 App 里提问：返回回答原文、商品卡（JSON）。仅列出来源，是否引用未知，要取检索词请[换入口](../reference/README.md#来源和检索词)，截图可选。基础版每条 `$0.0221`（约 ¥0.148），每千条 `$22.10`，没有月费，没采到不收费。

## 免费读取固定样例

```bash
python3 -m pip install askcrawl
```

```python
from askcrawl import AskCrawl, DEMO_KEY

client = AskCrawl(api_key=DEMO_KEY)  # 只读公开样例，不注册、不扣费
answer = next(a for a in client.answers("00000000-0000-4000-8000-0000000de300")
              if a["engine"] == "ernie.app")
print(answer["prompt"], answer["text"])
print([c.get("cited") for c in answer["citations"] or []])
```

## 基础版样例节选

回答由 AI 生成，AskCrawl 原样保存，没有核实其中的说法。节选省略网址。2026-11-29 采的真实回答，正文截短，14 条来源只列 2 条：

```json
{
  "engine": "ernie.app",
  "prompt": "敏感肌用什么防晒霜比较好？",
  "status": "answered",
  "text": "**敏感肌首选纯物理或无酒精配方，安耐晒粉金瓶、薇诺娜、芳珂口碑最稳**。\n\n### 🧴 按需求选：4款高口碑敏感肌防晒\n\n- **安耐晒 亲肤型防晒乳 粉金瓶**：**无酒精高倍防晒**，上脸温和不刺激，**普通洗面奶即可洗净**。\n- **薇诺娜 时光修护防晒乳**：**高倍防晒兼修护**，涂完不泛白，素颜出门自然…",
  "citations": [
    {
      "position": 1,
      "title": "后悔没早用！哪个牌子防晒霜最好用又便宜？口碑十大好用又平价防晒霜护肤党种草指南",
      "site_name": "百家号",
      "cited": null
    },
    {
      "position": 2,
      "title": "薇诺娜防晒霜值得买吗？2026年热门推荐的三款高性价比防晒霜，效果如何，敏感肌也能放心使用！",
      "site_name": "百家号",
      "cited": null
    }
  ],
  "products": [
    {
      "title": "薇诺娜【外防内养】时光修护防晒乳50g SPF50+PA++++抵御光老紧致抗皱 时光修护防晒乳50g *1支",
      "price_text": "100",
      "seller": "薇美护肤品小店",
      "platform": "jd"
    }
  ]
}
```

| 字段 | 是什么 | 拿来做什么 |
|---|---|---|
| `citations` | 基础版列出的来源 | 按网址对照原文 |
| `follow_ups` | AI 推荐用户接着问的问题 | 扩充问题库 |
| `products` | 商品、价格、标签、评分、卖家报价等 | 看自家商品有没有被推荐 |
| `images` | 回答里的图片和来源页 | 看哪些图片被用到 |

本入口只有来源清单。用没用上记未知，不能按未引用统计。

## 价格和时间

- 基础版每条 `$0.0221`（约 ¥0.148）。按条付费，提交前免费报价，`max_price` 是整次的上限。
- 新账户送 `$0.20`，同时未结最多 100 条，单条含附加项最多 `$0.03`。只用基础版、不加选项，分批可问 9 条。
- 采集失败免费。返回拒答或无回答状态时按所选档计费。
- 多久出结果：一半在 72 秒内，九成在约 29 分钟内。

## 能选什么

- **截图**：基础版，用 `screenshot=True` 请求截图和平台分享链接。截到才另收 `$0.0191`。仅加图时每条最高 `$0.0412`。超过试用单条上限，需先充值。

## 适合做什么

- 看京东商品
- 收集推荐追问

## 同一家的其他入口

- [文心网页](ernie.web.md)：网页，每条 `$0.0021`。
- [文心网页（可截图）](ernie.web_screenshot.md)：网页，每条 `$0.0191`。
- [百度 AI 搜索](baidu.ai_search.md)：网页，每条 `$0.00625`。

不同入口分开采、分开算。

[平台目录](README.md) · [按字段查](../reference/README.md) · [按问题找做法](../answers/README.md) · [官网参数与价格](https://www.askcrawl.com/zh/engines/ernie-app/?ref=gh-askcrawl&utm_source=github-docs&utm_content=zh-ernie.app) · 2026-12-28 · [English](../../en/platforms/ernie.app.md)
